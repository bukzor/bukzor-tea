# Mutation pass: `carry` (unit 026)

Written before any mutation, and before the tests were read.

## Behaviours a claim rests on

Claim T2 (what holds stays held; FROZEN, FAILURES_KEPT, DERIVED_STATE) and, through the view, T1 (holds means holds; GIVENS, SELF_CONTAINED, VALIDITY_APART) and T3 (BOUNDED_WORK, WRITE_SETS).

Judging (`judge.py`), T2 and T3:

- J1. A committed file that is gone from the copy is `removed`; one that differs (content or mode) is `changed`; neither is ever carried.
- J2. Only an addition is carried: a path already in the record is never in `carried`.
- J3. A path beneath a committed file is not addable (it would replace it).
- J4. Inside a committed `q=`/`a=` directory nothing is addable (`a=*` and `q=*` match only a directory no commit holds), at any depth, and by the right prefix (`a=`/`q=`, not any prefix).
- J5. The write set of each action is exact: propose adds `a=*/answer.yaml`, `a=*/notes.yaml`, `notes.yaml`; work adds a finding or sub-questions plus notes; decompose only sub-questions; compose a finding; accept `verdict.yaml`; nothing else, for each.
- J6. No action adds a name starting with `.` at any level of the path, `need.yaml`, `CLAUDE.md`, `CLAUDE.local.md` (the last name only), or a run record.
- J7. `**` (OTHER) is a file outside any `q=`/`a=` directory, at any depth, whose name, when at the top, is not a record's name.
- J8. Modes: only 100644 and 100755 are addable (no symlink); an ignored path is dropped as `ignored`, not as `not-addable`; a non-UTF-8 name is dropped.
- J9. Endings: a work run with both endings has neither carried (`two-endings`, both parts); a run holding an ending part without its mark has it dropped (`not-addable`); a decompose run with a finding keeps its sub-questions and drops the finding.
- J10. Bounds: more than 500 additions, or more than 4 MiB of them, drops all additions unread as `too-large`; exactly 500 / exactly 4 MiB does not; the committed files are still read and judged.
- J11. `judge_copy` reads only the copy and the ignore rules; ignore is asked of additions only.

View (`view.py`), T1:

- V1. A run sees its directory, never run records, always the tree's `CLAUDE.md`; an `a=` run also the `question.yaml` beside it; a `q=` run does not.
- V2. A run sees the `a=` directory of each answer its seen records name as a given, transitively, once each (a cycle ends); the prefix is stripped, a given outside the prefix is not lent.
- V3. A record that does not parse is skipped, not fatal; only `question.yaml` and `answer.yaml` name givens.

Commit (`commit.py`), T2:

- C1. Commit takes only the named paths, over ignore rules, whatever else is staged; a git refusal is a stop naming the command, exit, stdout, stderr.
- C2. A refused file is dropped alone: unstaged and removed from the working tree, the rest kept.

CLI (`cli.py`):

- L1. Exit 0 nothing dropped, 1 anything dropped, 2 PATH not beneath root or COPY not a directory; carried and dropped are shown as the tree shows them.

## What was run

- 201 mutants in `trash/copies/unit-026-carry` (a clone; harness and results in `trash/copies/unit-026-carry-harness/`: `mutants.py` is every mutant as a (file, old text, new text, claim) row, `res-*.jsonl` and `rerun*.jsonl` the outcomes). By file: `judge.py` 112, `view.py` 35, `commit.py` 35, `cli.py` 19. By claim tag: J 112, V 38 (35 in `view.py`, 3 in `cli.py`), C 35, L 16.
- Each mutant was run against, in order, carry's own non-page tests, carry's page test (`test_carry_page.py`, the try-it page rerun), then the drive and record tests that import carry (`drive/tests/test_carry.py`, `test_attack_c_git_refuses_a_carried_path.py`, `test_attack_c_two_drives_at_once_change_a_record.py`, `record/tests/test_lint_sub_questions.py`).
- Hosting fault, which cost most of the time: from about 17:15 the filesystem (btrfs) intermittently refused every `rename` with ENOSPC (metadata full, data free), so `git init`, `git checkout` and the editor failed, and about 20 mutants were first recorded "killed" by a `CalledProcessError` in a page test that was only the fault. Every such kill, and every kill by the drive tests, was rerun (up to six tries per failure that named `CalledProcessError`/"No space"); only assertion failures count as kills below. The fault cleared after the scratch clones of the other workers of this unit were deleted. Tests run for the last time with `TMPDIR` in tmpfs and `GIT_CONFIG_GLOBAL=/dev/null`, because the `git-localhost-store` hooks of this account fail under the same fault.

## Result

| | count |
| --- | --- |
| mutants | 201 |
| killed at once by the existing suites (carry's unit tests 107, carry's page test 23, the drive/record tests that import carry 12) | 142 |
| survived | 59 |
| of those, equivalent | 9 |
| of those, holes | 50 |
| holes killed after the new tests | 50 |
| tests added | 50 test functions in 5 files (about 90 cases with the parameters) |

Before the new tests the carry's own tests (page and unit) left 59 of 201 planted defects unnoticed, 50 of them real. The page test is the strongest net (23 kills, all of them a whole case of the page whose output changed). `commit.py` was covered only by the driver's turns (12 kills, all in `drive/tests/test_carry.py`), `judge_copy`, `cli.py` and the givens half of `view.py` by almost nothing.

## Gate: `uv run pytest packages -q`

Not shown green, and not for a reason in this package. With `TMPDIR` in tmpfs and `GIT_CONFIG_GLOBAL=/dev/null` (the workaround above), `packages/carry` passes whole (100 tests, including the page, run once this way; the 90 non-page ones several times), `black --check packages/carry` is clean and `basedpyright packages/carry` has 0 errors. The full `packages` run in this environment gave 344 failures, all `OSError`/`CalledProcessError` ENOSPC from throwaway repositories, and, with the workaround, 87 failures in `box/` and `drive/` tests (stand-in box and launches that the workaround's environment changes; not looked into: they are the other agents' packages, and they do not import anything I changed). Run on a healthy filesystem before relying on this.

## Survivors, each with its disposition

Equivalent mutants (no behaviour differs), set aside:

- `m20` (judge.py, J4): `if piece.endswith("=*"): => if piece.endswith("*"):`. `piece.endswith("*")` vs `"=*"`: the only pattern ending in `*` that reaches this line has `=*`; `OTHER` (`**`) returns earlier.
- `m44` (judge.py, J5): `"propose": {"answers": ("a=*/answer.yaml", "a=*/notes.yaml"), "notes": => "propose": {"answers": ("a=*/answer.`. a write set naming `need.yaml` is cut by `NEVER_ADDED` before any write set is read.
- `m84` (judge.py, J4): `for i in range(1, n.count("/") + 1)} => for i in range(0, n.count("/") + 1)}`. `""` joins into the committed set, but a key is `directory/...`, never empty.
- `m85` (judge.py, J4): `for i in range(1, n.count("/") + 1)} => for i in range(1, n.count("/") + 2)}`. the committed set then holds each file path too; a file path under `a=*` is already cut by the "beneath a committed file" rule.
- `m88` (judge.py, J3): `for i in range(1, name.count("/") + 1)         ) => for i in range(0, name.count("/") + 1)         )`. `name.split("/")[:0]` is `""`, never a record path.
- `m111` (judge.py, J9): `if reason is None:             carried |= files => if reason is None or part == "notes":             carried |`. a part `notes` is not in `ENDINGS`, so its `reason` is already `None`.
- `v25` (view.py, V3): `if isinstance(items, list) else [] => if items else []`. `items` truthy but not a list is a string or a mapping: iterating yields no mappings, so `[]` either way.
- `c16` (commit.py, C1): `argv, stdin=subprocess.DEVNULL, capture_output=True, text=True, check= => argv, capture_output=True, text=True`. `git add` and `git commit -m` never read stdin here; no input can reach them. (A `stdin` left open would matter only to a hook that reads it, and git gives hooks no stdin.)
- `l10` (cli.py, L1): `judge.judge_copy(args.action, root, directory, before, copy.resolve()) => judge.judge_copy(args.action, root, `. `copy` is only ever joined with a name and read; resolved or not it names the same files.

Holes: survived the existing suites, killed by the new test named (`test_file::test`, in `packages/carry/tests/`). The claim tag is that of the behaviour list above. (`m68` is killed only incidentally, by the same test as `m67`: `judge` is called on the names it is asked about, so a committed ignored name is skipped before it matters; it is nearly equivalent. `v16`, `lent |= more` removed, is not a survivor: the ring test hangs it, and the harness records the hang as a kill.)

| mutant | claim | change | killed by |
| --- | --- | --- | --- |
| `m04` | J7 | `names = lint.RECORDS["q"] / lint.RECORDS["a"] => names = lint.RECORDS["a"]` | `test_judge_edges::test_a_work_run_adds_no_other_record_that_a_q_direc` |
| `m07` | J7 | `nested = any(tree.kind_of(part) for part in parts) => nested = any(tree.kind_of(part) for ` | `test_judge_edges::test_a_work_run_adds_nothing_named_as_a_q_or_a_dire` |
| `m08` | J7 | `nested = any(tree.kind_of(part) for part in parts) => nested = tree.kind_of(parts[0]) is n` | `test_judge_edges::test_a_work_run_adds_nothing_named_as_a_q_or_a_dire` |
| `m09` | J5 | `if len(pieces) != len(parts): => if len(pieces) < len(parts):` | `test_judge_edges::test_a_work_run_adds_nothing_named_as_a_q_or_a_dire` |
| `m10` | J5 | `if len(pieces) != len(parts): => if len(pieces) > len(parts):` | `test_judge_edges::test_a_propose_run_adds_nothing_beneath_a_file_that` |
| `m11` | J5 | `if len(pieces) != len(parts):         return False => if False:         return False` | `test_judge_edges::test_a_work_run_adds_nothing_named_as_a_q_or_a_dire` |
| `m12` | J4 | `if not part.startswith(piece[:-1]): => if not part.startswith(piece[:-2]):` | `test_judge_edges::test_a_propose_run_adds_an_answer_directory_by_its_` |
| `m13` | J4 | `if not part.startswith(piece[:-1]):                 return False => if not part.startswith` | `test_judge_edges::test_a_propose_run_adds_an_answer_directory_by_its_` |
| `m23` | J3 | `if not name.startswith(directory + "/") or file.mode => if not name.startswith(directory) ` | `test_judge_edges::test_a_path_that_is_not_beneath_the_runs_directory_` |
| `m28` | J6 | `if any(p.startswith(".") for p in parts) or parts[-1] in NEVER_ADDED: => if parts[-1].star` | `test_judge_edges::test_a_dot_name_at_any_depth_of_an_addition_is_not_` |
| `m32` | J6 | `if any(p.startswith(".") for p in parts) or parts[-1] in NEVER_ADDED: => if any(p.startswi` | `test_judge_edges::test_only_a_file_named_for_instructions_is_refused_` |
| `m43` | J5 | `"propose": {"answers": ("a=*/answer.yaml", "a=*/notes.yaml"), "notes": => "propose": {"ans` | `test_judge_edges::test_a_propose_run_adds_an_answer_and_its_notes_and` |
| `m49` | J5 | `"compose": {"finding": FINDING, "notes": ("notes.yaml",)}, => "compose": {"finding": FINDI` | `test_judge_edges::test_a_compose_run_adds_its_notes_beside_its_findin` |
| `m57` | J10 | `MAX_ADDED_FILES = 500 => MAX_ADDED_FILES = 501` | `test_judge_copy::test_a_copy_that_adds_one_file_more_has_all_its_addi` |
| `m59` | J10 | `MAX_ADDED_BYTES = 4 * 2**20 => MAX_ADDED_BYTES = 4 * 2**20 + 1` | `test_judge_copy::test_a_copy_that_adds_one_byte_more_has_all_its_addi` |
| `m60` | J10 | `MAX_ADDED_BYTES = 4 * 2**20 => MAX_ADDED_BYTES = 4 * 2**20 - 1` | `test_judge_copy::test_a_copy_that_adds_four_mebibytes_has_them_judged` |
| `m61` | J10 | `over = len(added) > MAX_ADDED_FILES or => over = len(added) >= MAX_ADDED_FILES or` | `test_judge_copy::test_a_copy_that_adds_five_hundred_files_has_them_ju` |
| `m64` | J10 | `sum(listed[n] for n in added) => sum(listed[n] for n in listed)` | `test_judge_copy::test_a_copy_that_adds_four_mebibytes_has_them_judged` |
| `m67` | J8 | `[n for n in after if n not in before and git_path(n)] => [n for n in after if n not in bef` | `test_judge_copy::test_a_name_that_is_not_utf_8_is_dropped_and_does_no` |
| `m68` | J11 | `[n for n in after if n not in before and git_path(n)] => [n for n in after]` | `test_judge_copy::test_a_name_that_is_not_utf_8_is_dropped_and_does_no` |
| `m75` | J1 | `elif after[name] != file: => elif after[name].data != file.data:` | `test_judge_edges::test_a_committed_file_whose_mode_alone_changed_is_d` |
| `m108` | J9 | `reason = "not-addable"         elif => reason = "two-endings"         elif` | `test_judge_edges::test_a_work_run_that_leaves_no_finding_record_has_w` |
| `v04` | V1 | `n.startswith(d + "/") and not is_run_record(n) => n.startswith(d) and not is_run_record(n)` | `test_view::test_a_run_sees_a_directory_by_its_whole_name_not_by_a_nam` |
| `v08` | V1 | `seen = {n: files[n] for n in ["CLAUDE.md"] if n in files} / under(dire => seen = {n: files` | `test_view::test_a_run_sees_the_trees_claude_md_and_no_other_instructi` |
| `v13` | V1 | `seen /= {beside: files[beside]} if beside in files else {} => seen /= {beside: files[besid` | `test_view::test_a_run_on_an_answer_whose_question_is_not_beside_it_se` |
| `v20` | V3 | `if name.rsplit("/", 1)[-1] not in ("question.yaml", "answer.yaml"): => if name.rsplit("/",` | `test_view::test_a_question_s_given_is_lent_as_an_answer_s_is` |
| `v21` | V3 | `if name.rsplit("/", 1)[-1] not in ("question.yaml", "answer.yaml"): => if name.rsplit("/",` | `test_view::test_only_a_question_and_an_answer_name_givens` |
| `v23` | V3 | `items = record.get("givens") if isinstance(record, Mapping) else None => items = record.ge` | `test_view::test_a_record_that_does_not_name_givens_properly_is_skippe` |
| `v24` | V3 | `[g for g in items if isinstance(g, Mapping)] if isinstance(items, list => [g for g in item` | `test_view::test_a_record_that_does_not_name_givens_properly_is_skippe` |
| `v28` | V2 | `{a.removeprefix(lead) for a in named if isinstance(a, str) and a.start => {a.removeprefix(` | `test_view::test_a_given_answer_outside_the_trees_path_in_the_reposito` |
| `v31` | V3 | `for p, c in pairs if isinstance(p, str) and isinstance(c, str)] => for p, c in pairs if is` | `test_view::test_the_files_given_are_each_a_path_and_a_commit_in_that_` |
| `v32` | V3 | `for p, c in pairs if isinstance(p, str) and isinstance(c, str)] => for p, c in pairs]` | `test_view::test_the_files_given_are_each_a_path_and_a_commit_in_that_` |
| `v33` | V3 | `return [(p, c) for p, c in pairs => return [(c, p) for p, c in pairs` | `test_view::test_the_files_given_are_each_a_path_and_a_commit_in_that_` |
| `c01` | C1 | `["git", "add", "--force", "--", *paths], => ["git", "add", "--", *paths],` | `test_commit::test_commit_takes_a_path_that_an_ignore_rule_matches_and` |
| `c02` | C1 | `["git", "add", "--force", "--", *paths], => ["git", "add", "--force", *paths],` | `test_commit::test_commit_takes_a_path_that_an_ignore_rule_matches_and` |
| `c05` | C1 | `["git", "commit", "--quiet", "-m", message, "--", *paths], => ["git", "commit", "--quiet",` | `test_commit::test_commit_takes_a_path_that_an_ignore_rule_matches_and` |
| `c09` | C1 | `output = {"exit": done.returncode, "stdout": done.stdout, "stderr": do => output = {"exit"` | `test_commit::test_a_path_git_will_not_add_is_a_stop_that_names_the_co` |
| `c10` | C1 | `output = {"exit": done.returncode, "stdout": done.stdout, "stderr": do => output = {"exit"` | `test_commit::test_a_path_git_will_not_add_is_a_stop_that_names_the_co` |
| `c12` | C1 | `return {"stop": "commit", "command": argv, **output} => return {"stop": "commit", "command` | `test_commit::test_a_path_git_will_not_add_is_a_stop_that_names_the_co` |
| `c13` | C1 | `return {"stop": "commit", "command": argv, **output} => return {"stop": "add", "command": ` | `test_commit::test_a_path_git_will_not_add_is_a_stop_that_names_the_co` |
| `c17` | C1 | `argv, stdin=subprocess.DEVNULL, capture_output=True, text=True, check= => argv, stdin=subp` | `test_commit::test_a_path_git_will_not_add_is_a_stop_that_names_the_co` |
| `c18` | C2 | `except OSError:             refused.append(name)             continue => except OSError:  ` | `test_commit::test_a_file_the_working_tree_cannot_take_is_refused_alon` |
| `c20` | C2 | `except OSError:             refused.append(name)             continue => except OSError:  ` | `test_commit::test_a_file_the_working_tree_cannot_take_is_refused_alon` |
| `c22` | C2 | `if run("git", "add", "--force", "--", shown(root / name)).returncode = => if run("git", "a` | `test_commit::test_stage_takes_a_file_that_an_ignore_rule_matches` |
| `c32` | C2 | `"git", "rm", "--cached", "--quiet", "--ignore-unmatch", "--", *paths => "git", "rm", "--ca` | `test_commit::test_unstage_takes_every_named_file_out_of_the_index_and` |
| `c33` | C2 | `(root / name).unlink(missing_ok=True) => (root / name).unlink(missing_ok=False)` | `test_commit::test_unstage_of_a_file_that_is_not_there_or_not_staged_c` |
| `l02` | L1 | `return 2     if not copy.is_dir(): => return 1     if not copy.is_dir():` | `test_carry_cli::test_a_path_not_beneath_the_root_is_refused_with_exit_2` |
| `l03` | L1 | `if not copy.is_dir(): => if not copy.exists():` | `test_carry_cli::test_a_copy_that_is_not_a_directory_is_refused_with_exit_2` |
| `l06` | V2 | `prefix = "" if root == repo else str(root.relative_to(repo)) => prefix = "" if root != rep` | `test_carry_cli::test_a_copy_that_holds_what_it_was_lent_and_a_finding_carri` |
| `l07` | V2 | `prefix = "" if root == repo else str(root.relative_to(repo)) => prefix = ""` | `test_carry_cli::test_a_copy_that_holds_what_it_was_lent_and_a_finding_carri` |

## Survivors that touched a claim

One line each; all now killed. T2 is "what holds stays held", T1 "holds means holds" (what a run is lent), T3 the bounds.

- `m28` (T2, J6): only the last part of an addition was checked for a leading `.`, so `lib/.claude/settings.json` or `lib/.git/config` was carried: a dot directory at depth, the place a later run would load instructions from.
- `m04`, `m07`, `m08` (T2, J7): a file named `question.yaml` beside a finding, a file named `q=s` or one under `lib/q=s/`, carried as "code a check runs" (a `q=`/`a=` name or a `q=` record name inside an `a=` directory).
- `m09`, `m10`, `m11` (T2, J5): the write-set pattern length was not required to equal the path's: `notes.yaml/t.py` or a bare file `a=new` in a propose run matched `notes.yaml` / `a=*/answer.yaml`.
- `m12`, `m13` (T2, J4): `a=*`/`q=*` matched by `a`/`q` alone, not `a=`/`q=`: `ax/answer.yaml` carried as an answer directory.
- `m43`, `m49` (T3, J5): a propose run's answer directory could hold a `finding.yaml`; a compose run lost its `notes.yaml`. The ending sets of the table were checked only through the definitions' frontmatter.
- `m75` (T2, J1): a committed file whose mode alone changed was not reported `changed`.
- `m108` (T3, J9): a finding's loose files with no `finding.yaml` were reported `two-endings` and not `not-addable`.
- `m57`, `m59`, `m60`, `m61`, `m64` (T3, J10): the bound was held only by tests that rewrote the constant; its value (500 files, 4 MiB), both edges, and that committed bytes do not count against it were not.
- `m23` (T2, J3): a path outside the run's directory but sharing its prefix. Unreachable with a real directory (every directory begins `q=`, so no pattern matches the longer path anyway); the test uses a plain directory name to pin the rule.
- `m67`, `m68` (T3, J8): judging a copy with a non-UTF-8 name never asked `git check-ignore` about it; no test made one.
- `v04`, `v08`, `v13`, `v20`, `v21`, `v23`, `v24`, `v28`, `v31`, `v32`, `v33` (T1, V1 to V3): a run lent a sibling directory (`a=yy` for `a=y`), a `CLAUDE.local.md`, a crash when no question sits beside an answer, givens read from the wrong records or from one that does not parse, a given outside the tree's path in the repository lent, and `given_files` (never tested at all).
- `c01`, `c02`, `c05` (T2, C1): `commit` without `--force`, or without `--`, still passed every test: an ignored path, or one that looks like an option, was not committed or was read as an option.
- `c09`, `c10`, `c12`, `c13`, `c17` (T2, C1): the stop a refusing git produces: its stdout and stderr, its command, its name.
- `c18`, `c20`, `c22`, `c32`, `c33` (T2, C2): `stage` and `unstage`: a file the working tree refuses, an ignored file, two files unstaged, a file already gone.
- `l02`, `l03`, `l06`, `l07` (L1): the exit codes of `ratchet carry` and its prefix for a tree inside a larger repository (the page demo is a repository of its own, so `prefix` was always empty).

## Tests added

All in `packages/carry/tests/`, each of a behaviour and each killing at least one mutant above; none weakens or edits an existing test, but for nine tests appended to `test_view.py` and its imports.

- `test_judge_edges.py` (13 functions): the edges of the write sets: names, depths, prefixes, modes, the loose files of a finding, a dot name at depth.
- `test_judge_copy.py` (9): `judge_copy` on disk: the bound at 500 files and 4 MiB (and one past), what the record holds not counting, ignore rules, a non-UTF-8 name, a copy past the bound still reporting what it changed.
- `test_commit.py` (13): `commit`, `stage`, `unstage` in a repository of their own.
- `test_carry_cli.py` (6): `ratchet carry` on a tree inside a larger repository: lines, exit codes 0, 1, 2.
- `test_view.py` (9 appended): sibling names, instructions, givens of a question, non-givens records, records that do not parse, the prefix, a ring of givens, `given_files`.

## What the source does that I think is wrong

Nothing I would call a bug. Four things worth a look, none changed:

1. `view.view` and `judge.judge` take `directory == "."` (`PATH` equal to `--root`, which `cli.run` accepts) without complaint: the view is then empty, because `under(".")` looks for `"./"`, and every addition is `not-addable`. Exit 1 with a page of drops is a poor answer to a mistaken argument; exit 2 would say so.
2. A given whose answer path has a trailing slash or a `..` is silently not lent (`under` needs the exact directory). It fails closed, but the run then lacks the answer without a word.
3. `judge.matches` and `part_of` agree on `.`-names by `any(...)` over every part, but `CLAUDE.md` only by the last part (`parts[-1] in NEVER_ADDED`): a directory called `CLAUDE.md` holding code is carried. Harmless (a directory is not loaded as instructions), and now pinned by a test, but if the intent is "never a name instructions might load from", `any(...)` over the parts is the stricter reading.
4. `commit.stage` creates the parent directories of a file the working tree then refuses to hold, and `unstage` removes only the file: empty directories are left in the working tree. git does not see them.

The environment, not the source: this package's page tests and every git-using test fail under ENOSPC from the btrfs metadata fault described above, with no sign of it but a `CalledProcessError`; and they run `git init` through this account's `git-localhost-store` hook, which writes one directory per throwaway repository into `~/.local/state/git-localhost-store/repos/` (32,492 entries, 6.7 MB, on 2026-12-15). That directory is not mine to prune.
