"""Mutants for packages/record/src. Each: (id, file under measure2/, old, new, what it tests).

old must occur exactly once in the file. Paths are relative to measure2/.
"""

D = "packages/record/src/record/derive.py"
L = "packages/record/src/record/lint.py"
S = "packages/record/src/record/schemas.py"
T = "packages/record/src/record/tree.py"
G = "packages/record/src/record/git.py"
C = "packages/record/src/record/cli.py"
R = "packages/record/src/record/run_record.py"
I = "packages/record/src/record/isolated_git.py"

MUTANTS = [
    # derive.py: answer_state, question_state, underdefined, ready
    ("D01", D, 'if verdict == "broken":', 'if verdict == "brokenX":', "broken verdict never counts"),
    ("D02", D, 'elif verdict == "accepted" and finding == "supported":', 'elif verdict == "accepted":', "accepted holds without supported"),
    ("D03", D, 'elif verdict == "accepted" and finding == "refuted":', 'elif verdict == "accepted" and finding is not None:', "accepted fails for any finding"),
    ("D04", D, 'has_finding, has_verdict = valid(answer, "finding.yaml"), valid(answer, "verdict.yaml")', 'has_finding, has_verdict = valid(answer, "finding.yaml"), "verdict.yaml" in answer.records', "invalid verdict counts as present"),
    ("D05", D, 'verdict = field(answer, "verdict.yaml", "verdict") if has_verdict else None', 'verdict = field(answer, "verdict.yaml", "verdict")', "invalid verdict's value used"),
    ("D06", D, 'finding = field(answer, "finding.yaml", "finding") if has_finding else None', 'finding = field(answer, "finding.yaml", "finding")', "invalid finding's value used"),
    ("D07", D, "elif has_finding and not has_verdict:", "elif has_finding:", "worked ignores verdict presence"),
    ("D08", D, "elif not has_finding and questions(answer):", "elif questions(answer):", "decomposed ignores finding"),
    ("D09", D, 'holds = any(answer_state(a) == "holds" for a in answers(question))', 'holds = any(answer_state(a) in ("holds", "fails") for a in answers(question))', "question answered by a failed answer"),
    ("D10", D, 'return "answered" if holds else "open"', 'return "open" if holds else "answered"', "question_state inverted"),
    ("D11", D, 'record["result-form"] is None', 'record["result-form"] is not None', "underdefined inverted"),
    ("D12", D, 'if question_state(node) == "answered":', 'if question_state(node) == "open":', "answered question still proposed"),
    ("D13", D, 'if all(question_state(q) == "answered" for q in questions(node)):', 'if any(question_state(q) == "answered" for q in questions(node)):', "compose with one sub-question answered"),
    ("D14", D, 'yield "decompose" if question and underdefined(question) else "work", node', 'yield "decompose" if question else "work", node', "decompose for any question"),
    ("D15", D, 'case "holds" | "fails" | "broken":', 'case "holds" | "fails":', "broken answer still gets child actions"),
    ("D16", D, 'yield "accept", node', "pass", "accept never ready"),
    ("D17", D, "yield from ready(child, node if node.kind == \"q\" else None)", "yield from ready(child, None)", "sub-question loses its answer context"),
    ("D18", D, 'if child.kind == "a"', 'if child.kind == "q"', "answers() returns questions"),
    ("D19", D, 'LIVE: frozenset[AnswerState] = frozenset({"proposed", "decomposed", "worked"})', 'LIVE: frozenset[AnswerState] = frozenset({"proposed", "worked"})', "decomposed not live"),
    ("D20", D, "return schema.is_valid(node.records[record])", "return True", "valid() always true"),
    # derive.py: stalled, next_actions, ordering, roles
    ("D21", D, "if match and match[\"role\"] == role:", "if match:", "stalled counts every role"),
    ("D22", D, "sorted(runs, key=lambda run: run[0])[-2:]", "sorted(runs, key=lambda run: run[0])[:2]", "stalled looks at the first two runs"),
    ("D23", D, "return len(last) == 2 and all(", "return len(last) >= 1 and all(", "one run suffices to stall"),
    ("D24", D, 'record.get("saw") == node.digest', 'record.get("saw") is not None', "any saw stalls"),
    ("D25", D, "sorted(runs, key=lambda run: run[0])[-2:]", "sorted(runs, key=lambda run: run[0], reverse=True)[-2:]", "stalled uses oldest runs"),
    ("D26", D, "key=lambda pair: STAGE[pair[0]]", "key=lambda pair: -STAGE[pair[0]]", "order reversed"),
    ("D27", D, '"accept": 0, "compose": 1', '"accept": 4, "compose": 1', "accept sorted last"),
    ("D28", D, '"compose": "work",', '"compose": "propose",', "compose recorded under wrong role"),
    # derive.py: amounts and spend
    ("D29", D, "if isinstance(value, bool) or not isinstance(value, (int, float)):", "if not isinstance(value, (int, float)):", "bool counts as a number"),
    ("D30", D, "return value if math.isfinite(value) and value >= 0 else None", "return value if value >= 0 else None", "infinite amount allowed"),
    ("D31", D, "return value if math.isfinite(value) and value >= 0 else None", "return value if math.isfinite(value) and value > 0 else None", "zero amount refused"),
    ("D32", D, 'amount(billed.get("dollars"))', 'amount(billed.get("dollars", 0))', "missing dollars counted as zero, not uncosted"),
    ("D33", D, "spent_dollars = round(sum(cost for cost in costs if cost is not None), 6)", "spent_dollars = round(sum(cost for cost in costs if cost is not None), 2)", "dollar rounding"),
    ("D34", D, 'spent = spent_dollars if unit == "dollars" else spent_tokens', 'spent = spent_tokens if unit == "dollars" else spent_dollars', "spent in wrong unit"),
    ("D35", D, "limit - spent,", "limit - spent - 1,", "remaining off by one"),
    ("D36", D, "cost is None or record.get(\"uncosted\") is True", "cost is None", "marked uncosted not counted"),
    ("D37", D, "last = rows[-1] if isinstance(rows, list) and rows else None", "last = rows[0] if isinstance(rows, list) and rows else None", "first limit row in force"),
    ("D38", D, "for unit in UNITS:", "for unit in reversed(UNITS):", "unit precedence"),
    ("D39", D, 'value = record.get("tokens") if isinstance(record, Mapping) else None', 'value = record.get("tokens", 0) if isinstance(record, Mapping) else None', "EQUIVALENT candidate: missing tokens is 0 either way"),
    ("D40", D, "return value if isinstance(value, int) and amount(value) is not None else 0", "return value if amount(value) is not None else 0", "float tokens counted"),
    ("D41", D, "return value if value else DEFAULT_BUDGET_MINUTES", "return value if value is not None else DEFAULT_BUDGET_MINUTES", "zero budget kept"),
    ("D42", D, "DEFAULT_BUDGET_MINUTES = 30", "DEFAULT_BUDGET_MINUTES = 31", "default budget value"),
    # lint.py
    ("L01", L, 'if "check" not in node.executable:', 'if "check" not in node.files:', "non-executable check accepted"),
    ("L02", L, 'if "result.json" not in node.files:', 'if "result.json" not in node.executable:', "result.json must be executable"),
    ("L03", L, 'if node.kind != "a" or "finding.yaml" not in node.files:\n        return\n    if "check" not in node.executable:', 'if node.kind != "a":\n        return\n    if "check" not in node.executable:', "finding evidence required of every answer"),
    ("L04", L, 'if question_state(question) != "answered":', 'if question_state(question) == "answered":', "underdefined inverted"),
    ("L05", L, "for question in questions(node):", "for question in questions(node)[1:]:", "first sub-question not checked"),
    ("L06", L, 'yield node.path, "a verdict needs a finding"', "pass", "verdict without finding allowed"),
    ("L07", L, "if not accept:", "if accept is None:", "verdict without accept run allowed"),
    ("L08", L, "for agent in sorted(work & accept):", "for agent in sorted(work | accept):", "agent-overlap rule inverted"),
    ("L09", L, "for name in node.files if run_role(name) == role}", "for name in node.files if run_role(name) is not None}", "every run counts as work/accept"),
    ("L10", L, "if repo is None or not git.object_exists(repo, commit, path):", "if repo is None:", "given commit not checked"),
    ("L11", L, 'if found is None or answer_state(found) != "holds":', "if found is None:", "given answer need not hold"),
    ("L12", L, 'if "ruling" in given and not (node.kind == "q" and node.path.parent == root):', 'if "ruling" in given and not (node.kind == "q"):', "ruling allowed in a sub-question"),
    ("L13", L, "elif isinstance(path, str) and isinstance(commit, str):", "elif isinstance(path, str):", "path given without commit"),
    ("L14", L, 'elif schema is None and run_role(name) is None:', "elif schema is None:", "unknown files reported"),
    ("L15", L, "elif name not in UNSCHEMED and name in node.records:", "elif name in node.records:", "unschemed files validated"),
    ("L16", L, 'if role is not None and field(node, name, "role") != role:', "if role is not None and False:", "run role field not checked"),
    ("L17", L, "if own is not None and own not in node.files:", "if own is not None and own not in node.records:", "unparsable own record counted absent"),
    ("L18", L, 'return "run" if role in RUN_ROLES[kind] else None', 'return "run"', "run role a directory does not hold accepted"),
    ("L19", L, 'expected = {"root": "q", "q": "a", "a": "q"}[node.kind]', 'expected = {"root": "q", "q": "a", "a": "a"}[node.kind]', "shape rule"),
    ("L20", L, '"q": frozenset({"question.yaml", "need.yaml", "notes.yaml"}),', '"q": frozenset({"question.yaml", "need.yaml"}),', "notes.yaml not a q record"),
    ("L21", L, '"a": frozenset({"work", "accept"}),', '"a": frozenset({"work"}),', "accept run not held by a"),
    ("L22", L, '"root": frozenset({"spend-limit.yaml"}),', '"root": frozenset(),', "spend-limit not a root record"),
    ("L23", L, 'RUN = re.compile(r"run\\.(?P<role>[a-z]+)\\.[1-9][0-9]*\\.yaml")', 'RUN = re.compile(r"run\\.(?P<role>[a-z]+)\\.[0-9]*\\.yaml")', "run number may be zero"),
    # schemas.py
    ("S01", S, 'return base.is_type(instance, "number") and math.isfinite(', 'return base.is_type(instance, "number") and not math.isinf(', "NaN admitted as a number"),
    # tree.py
    ("T01", T, "for part in (name.encode(), file.mode.encode(), file.data):", "for part in (name.encode(), file.data):", "digest ignores modes"),
    ("T02", T, 'if RUN_RECORD.fullmatch(name.rsplit("/", 1)[-1]):', "if RUN_RECORD.fullmatch(name):", "nested run records in digest"),
    ("T03", T, 'names += [d for d in dirs if (here / d).is_symlink()]', "names += []", "symlinked directories not listed"),
    ("T04", T, '"100755" if mode & stat.S_IXUSR else "100644"', '"100644"', "executable bit not seen"),
    ("T05", T, 'elif file.mode in ("100644", "100755"):', 'elif file.mode in ("100644", "100755", "120000"):', "symlink treated as record file"),
    ("T06", T, 'if (k := kind_of(d))],', 'if (k := kind_of(d)) == "q"],', "answer subdirectories dropped"),
    ("T07", T, "except (yaml.YAMLError, RecursionError) as error:", "except yaml.YAMLError as error:", "deep nesting crashes instead of not parsing"),
    ("T08", T, 'if not name.endswith((".yaml", ".json")):', 'if not name.endswith(".yaml"):', "json records not parsed"),
    ("T09", T, "if self.check_event(yaml.AliasEvent):", "if False:", "aliases allowed"),
    ("T10", T, 'if tag != "tag:yaml.org,2002:timestamp"]', 'if tag != "tag:yaml.org,2002:bool"]', "bool resolver removed"),
    ("T11", T, "yield from walk(child)", "pass", "walk not recursive"),
    ("T12", T, 'if name.startswith("q="):', 'if name.startswith("q"):', "q-prefix too loose"),
    ("T13", T, 'return File(os.fsencode(os.readlink(path)), "120000")', 'return File(b"", "other")', "symlink hidden from the tree"),
    ("T14", T, '    except OSError:\n        pass\n    return File(b"", "other")', '    except ValueError:\n        pass\n    return File(b"", "other")', "unreadable file raises"),
    ("T15", T, "unreadable[name] = str(error)", "pass", "parse error swallowed"),
    # git.py
    ("G01", G, '"--diff-filter=MDT",', '"--diff-filter=MDTA",', "additions count as edits"),
    ("G02", G, '"--no-renames",', "", "renames not split"),
    ("G03", G, 'if kind == "blob" and mode in BLOB_MODES:', "if kind == \"blob\" and mode in BLOB_MODES[:2]:", "symlinks not in committed record"),
    ("G04", G, "if listing.returncode != 0:", "if listing.returncode == 0:", "committed listing error inverted"),
    # cli.py
    ("C01", C, "if kind is None or args.role not in lint.RUN_ROLES[kind]:", "if kind is None:", "run of a role not held is recorded"),
    ("C02", C, 'question = directory if kind == "q" else directory.parent', 'question = directory.parent if kind == "q" else directory', "budget read from the wrong question"),
    ("C03", C, 'spend["remaining"] <= 0', 'spend["remaining"] < 0', "spend exit at zero remaining"),
    ("C04", C, 'root = tree.committed(Path(args.root).resolve())', 'root = tree.load(Path(args.root).resolve())', "record read from working tree"),
    ("C05", C, "return 1 if problems else 0", "return 0", "lint exit status lost"),
    ("C06", C, "return 1 if changes else 0", "return 0", "edits-after-acceptance exit status lost"),
    ("C07", C, 'git.changes(root.path, "q=*")', 'git.changes(root.path, "*")', "edits scan pathspec too wide"),
    ("C08", C, '"budget-minutes": derive.budget_minutes(tree.load_node(question, "q")),', '"budget-minutes": derive.DEFAULT_BUDGET_MINUTES,', "question budget ignored"),
    ("C09", C, "    if errors:\n        return 1", "    if errors:\n        return 0", "invalid run exit status lost"),
    ("C10", C, "derive.next_actions(root)", "derive.stalled_actions(root)", "next lists stalled actions"),
    # run_record.py
    ("R01", R, "while (name := f\"run.{role}.{n}.yaml\") in taken or (directory / name).exists():", "while (name := f\"run.{role}.{n}.yaml\") in taken:", "existing run record overwritten"),
    ("R02", R, "assert not errors, (directory, errors)", "assert True, (directory, errors)", "invalid run written"),
    ("R03", R, "n = 1", "n = 0", "run numbering starts at zero"),
    # isolated_git.py
    ("I01", I, "if INVOCATION.fullmatch(p.name))", "if INVOCATION.search(p.name))", "invocation name matched loosely"),
    ("I02", I, "if not SUITE.search(name) or (mine and mine in name)", "if not SUITE.search(name)", "own store entries not kept"),
    ("I03", I, "if before is None or after is None:", "if before is None:", "no store crashes"),
]
