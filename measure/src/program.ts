/**
 * A package's sources, checked by basedpyright's own program, in process: its parse trees, its type evaluator and
 * its diagnostics. `pyright-internal` is private and unversioned; it is built at the pin by `../pyright/build.sh`,
 * and imported as `#pyright/*` (`../package.json`).
 */

import type * as nodeFs from 'node:fs';
import * as fs from 'node:fs';
import * as path from 'node:path';

import type { Program } from '#pyright/analyzer/program';
import { AnalyzerService } from '#pyright/analyzer/service';
import type { TypeEvaluator } from '#pyright/analyzer/typeEvaluatorTypes';
import { initializeDependencies } from '#pyright/common/asyncInitialization';
import { CommandLineOptions } from '#pyright/common/commandLineOptions';
import { NullConsole } from '#pyright/common/console';
import { DiagnosticCategory } from '#pyright/common/diagnostic';
import { type FileSystem, type Stats, VirtualDirent } from '#pyright/common/fileSystem';
import { FullAccessHost } from '#pyright/common/fullAccessHost';
import { NoAccessHost } from '#pyright/common/host';
import { RealTempFile, createFromRealFileSystem } from '#pyright/common/realFileSystem';
import { createServiceProvider } from '#pyright/common/serviceProviderExtensions';
import { Uri } from '#pyright/common/uri/uri';
import type { ModuleNode } from '#pyright/parser/parseNodes';
import { PyrightFileSystem } from '#pyright/pyrightFileSystem';

const PYRIGHT = path.resolve(__dirname, '../pyright');
const CLONE = path.join(PYRIGHT, 'basedpyright');
/** `pyright-internal`'s package directory: it holds `typeshed-fallback/`. */
const PYRIGHT_INTERNAL = path.join(CLONE, 'packages/pyright-internal');
/** Where the default configuration's project is seen; nothing there is read from disk. */
const DEFAULT_PROJECT = path.join(PYRIGHT, 'default-project');

/** A package's import name, and its modules' sources by path relative to its root (`pump.py`, `sub/x.py`), as
 * `measure/scorer/trees.py`'s `Sources`. */
export interface Sources {
    readonly package: string;
    readonly modules: Readonly<Record<string, string>>;
}

/** One module of the package. */
export interface Module {
    /** Its path relative to the package's root, as in `Sources`. */
    readonly path: string;
    /** Its path dotted, without `.py` (`sub.x`, `__init__`): the module part of a `Part`'s qualname. */
    readonly name: string;
    readonly uri: Uri;
    readonly tree: ModuleNode;
}

/** A diagnostic as the CLI's `--outputjson` gives it; `line` and `character` count from 0. Hints (unreachable,
 * unused, deprecated) are no diagnostic here, as the CLI does not report them. */
export interface Diagnostic {
    /** Its module's path, as in `Sources`. */
    readonly path: string;
    readonly line: number;
    readonly character: number;
    readonly severity: 'error' | 'warning' | 'information';
    readonly rule: string | undefined;
    readonly message: string;
}

/** A package's program. Its modules are parsed; types are evaluated as they are asked for. */
export interface CheckedPackage {
    readonly program: Program;
    readonly evaluator: TypeEvaluator;
    /** In order of path. */
    readonly modules: readonly Module[];
    /** Checks every module, then gives what it reports, by module in order of path. */
    diagnostics(): Diagnostic[];
    dispose(): void;
}

/**
 * The program of a package, from its sources, as basedpyright's CLI would check it.
 *
 * With `config`, a directory, the sources are seen in place of the directory `config/<package>` (whatever is on disk
 * there is not seen), under that directory's configuration and Python environment, as `cd config && basedpyright`
 * finds them. Without it, they are seen under a default project: a `pyrightconfig.json` of `{}` (basedpyright's
 * defaults), no Python environment (typeshed's standard library alone), and Python 3.14, whatever lies around it.
 *
 * Every module is checked, whether or not the configuration excludes it.
 */
export async function checkPackage(sources: Sources, config?: string): Promise<CheckedPackage> {
    assertBuiltAtPin();
    await initializeDependencies(); // pyright's TOML parser, for `pyproject.toml`
    (global as { __rootDirectory?: string }).__rootDirectory = PYRIGHT_INTERNAL;

    const project = config === undefined ? DEFAULT_PROJECT : path.resolve(config);
    const root = path.join(project, sources.package);
    const paths = Object.keys(sources.modules).sort();
    const files = new Map(paths.map((p) => [path.join(root, p), sources.modules[p]!]));
    // A configuration with no settings, but one: a `pyproject.toml` without a `[tool.pyright]` section is passed over,
    // and the search goes on up the directories above, where it may find a repository's settings and `.venv`.
    if (config === undefined) files.set(path.join(project, 'pyrightconfig.json'), '{}');

    const console = new Console();
    const tempFile = new RealTempFile();
    const fileSystem = new Overlay(createFromRealFileSystem(tempFile, console), root, files);
    const serviceProvider = createServiceProvider(fileSystem, console, tempFile);
    const service = new AnalyzerService('measure', serviceProvider, {
        console,
        hostFactory: () => (config === undefined ? new NoAccessHost() : new FullAccessHost(serviceProvider)),
        skipScanningUserFiles: true,
        shouldRunAnalysis: () => false,
    });
    const options = new CommandLineOptions(project, false);
    options.languageServerSettings.checkOnlyOpenFiles = false;
    service.setOptions(options);
    console.raise();

    const program = service.backgroundAnalysisProgram.program;
    const modules = paths.map((p) => {
        const uri = Uri.file(path.join(root, p), serviceProvider);
        return { path: p, name: p.replace(/\.py$/, '').split('/').join('.'), uri };
    });
    program.setTrackedFiles(modules.map((m) => m.uri));
    const parsed = modules.map((m) => {
        const tree = program.getParseResults(m.uri)?.parserOutput.parseTree;
        if (!tree) throw new Error(`${m.uri.getFilePath()}: not parsed`);
        return { ...m, tree };
    });
    const evaluator = program.evaluator;
    if (!evaluator) throw new Error('the program has no type evaluator');

    return {
        program,
        evaluator,
        modules: parsed,
        diagnostics() {
            while (program.analyze()) {
                // until every tracked file is checked
            }
            return parsed.flatMap((m) =>
                (program.getSourceFileInfo(m.uri)?.sourceFile.getDiagnostics(program.configOptions) ?? []).flatMap(
                    (d) => {
                        const severity = SEVERITIES.get(d.category);
                        if (!severity) return [];
                        const { line, character } = d.range.start;
                        return [{ path: m.path, line, character, severity, rule: d.getRule(), message: d.message }];
                    },
                ),
            );
        },
        dispose: () => service.dispose(),
    };
}

const SEVERITIES = new Map<DiagnosticCategory, Diagnostic['severity']>([
    [DiagnosticCategory.Error, 'error'],
    [DiagnosticCategory.Warning, 'warning'],
    [DiagnosticCategory.Information, 'information'],
]);

/**
 * Throws unless the build of `pyright-internal` is of the pinned tag (`../pyright/version`), from its clone as it
 * stands. Whatever uses the internals calls it first, so a stale build fails loudly.
 */
export function assertBuiltAtPin(): void {
    const tag = `v${fs.readFileSync(path.join(PYRIGHT, 'version'), 'utf8').trim()}`;
    const read = (file: string) => (fs.existsSync(file) ? fs.readFileSync(file, 'utf8').trim() : '(absent)');
    const built = read(path.join(CLONE, 'built'));
    const head = read(path.join(CLONE, '.git/HEAD'));
    if (built !== `${tag} ${head}`) {
        throw new Error(
            `pyright-internal is not built at the pin ${tag}: built ${built}, clone at ${head}. ` +
                'Run `pnpm run build:pyright` in measure/.',
        );
    }
}

/** Pyright's messages, silent except for errors, which throw once the program is configured. */
class Console extends NullConsole {
    private readonly errors: string[] = [];
    override error(message: string): void {
        this.errors.push(message);
    }
    raise(): void {
        if (this.errors.length) throw new Error(`pyright: ${this.errors.join('\n')}`);
    }
}

/**
 * The real file system, but with the directory `root` holding exactly `files` (absolute path to text), whatever is on
 * disk there. A file of `files` outside `root` is seen beside it (the default project's `pyrightconfig.json`). The
 * directories that hold them are seen to exist, with them among their entries.
 */
class Overlay extends PyrightFileSystem {
    /** Each directory seen, by its absolute path, to the names of the files and directories seen in it. */
    private readonly dirs = new Map<string, Map<string, 'file' | 'dir'>>();

    constructor(
        real: FileSystem,
        private readonly root: string,
        private readonly files: ReadonlyMap<string, string>,
    ) {
        super(real);
        this.dirs.set(root, new Map());
        for (const file of [root, ...files.keys()]) {
            for (let child = file, dir = path.dirname(file); dir !== child; child = dir, dir = path.dirname(dir)) {
                if (!this.dirs.has(dir)) this.dirs.set(dir, new Map());
                this.dirs.get(dir)!.set(path.basename(child), child === file && files.has(file) ? 'file' : 'dir');
            }
        }
    }

    /** Whether `p` is in `root`, where the disk is not seen. */
    private hides(p: string): boolean {
        return p === this.root || p.startsWith(this.root + path.sep);
    }

    override existsSync(uri: Uri): boolean {
        const p = uri.getFilePath();
        return this.files.has(p) || this.dirs.has(p) || (!this.hides(p) && super.existsSync(uri));
    }

    override readdirEntriesSync(uri: Uri): nodeFs.Dirent[] {
        const p = uri.getFilePath();
        const seen = this.dirs.get(p);
        if (!seen) return super.readdirEntriesSync(uri);
        const real = this.hides(p) || !super.existsSync(uri) ? [] : super.readdirEntriesSync(uri);
        return [
            ...real.filter((e) => !seen.has(e.name)),
            ...[...seen].map(([name, kind]) => new VirtualDirent(name, kind === 'file', p)),
        ];
    }

    override readFileSync(uri: Uri, encoding?: null): Buffer;
    override readFileSync(uri: Uri, encoding: BufferEncoding): string;
    override readFileSync(uri: Uri, encoding?: BufferEncoding | null): string | Buffer {
        const text = this.files.get(uri.getFilePath());
        if (text !== undefined) return encoding ? text : Buffer.from(text);
        this.refuseHidden(uri);
        return encoding ? super.readFileSync(uri, encoding) : super.readFileSync(uri);
    }

    override readFile(uri: Uri): Promise<Buffer> {
        return Promise.resolve(this.readFileSync(uri));
    }

    override readFileText(uri: Uri, encoding: BufferEncoding = 'utf8'): Promise<string> {
        return Promise.resolve(this.readFileSync(uri, encoding));
    }

    override statSync(uri: Uri): Stats {
        const p = uri.getFilePath();
        const text = this.files.get(p);
        if (text !== undefined) return stats('file', Buffer.byteLength(text));
        if (this.dirs.has(p) && (this.hides(p) || !super.existsSync(uri))) return stats('dir', 0);
        this.refuseHidden(uri);
        return super.statSync(uri);
    }

    override realpathSync(uri: Uri): Uri {
        return this.seen(uri) ? uri : super.realpathSync(uri);
    }

    override realCasePath(uri: Uri): Uri {
        return this.seen(uri) ? uri : super.realCasePath(uri);
    }

    private seen(uri: Uri): boolean {
        const p = uri.getFilePath();
        return this.files.has(p) || this.hides(p) || (this.dirs.has(p) && !super.existsSync(uri));
    }

    private refuseHidden(uri: Uri): void {
        if (this.hides(uri.getFilePath())) {
            throw Object.assign(new Error(`ENOENT: ${uri.getFilePath()}`), { code: 'ENOENT' });
        }
    }
}

function stats(kind: 'file' | 'dir', size: number): Stats {
    return {
        size,
        mtimeMs: 0,
        ctimeMs: 0,
        isFile: () => kind === 'file',
        isDirectory: () => kind === 'dir',
        isBlockDevice: () => false,
        isCharacterDevice: () => false,
        isSymbolicLink: () => false,
        isFIFO: () => false,
        isSocket: () => false,
    };
}
