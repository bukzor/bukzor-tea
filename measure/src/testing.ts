import { DiagnosticSink } from '#pyright/common/diagnosticSink';
import type { ModuleNode } from '#pyright/parser/parseNodes';
import { ParseOptions, Parser } from '#pyright/parser/parser';

import { assertBuiltAtPin } from './program';

/** The parse tree of one Python source (3.14) alone, with no program around it: for tests of what is read from
 * syntax. A syntax error throws, with pyright's messages. */
export function parseModule(source: string): ModuleNode {
    assertBuiltAtPin();
    const sink = new DiagnosticSink();
    const { parseTree } = new Parser().parseSourceFile(source, new ParseOptions(), sink).parserOutput;
    const errors = sink.getErrors();
    if (errors.length) {
        throw new SyntaxError(`syntax error: ${errors.map((e) => e.message).join('; ')}\n${source}`);
    }
    return parseTree;
}
