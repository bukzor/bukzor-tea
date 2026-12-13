#!/usr/bin/env -S python3 -I
"""Compute each run's read footprint from its transcript; write result.json.

Not run by `check` (the transcripts are outside the repository and unpinned);
`check` recomputes the table from result.json and the two given files.

Definition (see result.json "definition").
"""
import glob, json, os, re, shlex, subprocess, sys
from statistics import median

HERE = os.path.dirname(os.path.abspath(__file__))
GIVENS = {
    "pilot-1": ("6ca235d9", "measure/harness/runs/pilot-1.jsonl"),
    "pilot-2": ("18a4b357", "measure/harness/runs/pilot-2.jsonl"),
}
SHOW = {"cat", "grep", "egrep", "rg", "nl", "awk", "less", "more", "bat"}


def lines_of(path):
    try:
        return open(path, errors="replace").read().splitlines()
    except OSError:
        return []


def line_sets(run_dir):
    """Program-source and test line sets: pristine (git HEAD) plus final state."""
    work = os.path.join(run_dir, "work")
    prog, test = set(), set()
    names = subprocess.run(["git", "-C", work, "ls-tree", "-r", "HEAD", "--name-only"],
                           capture_output=True, text=True).stdout.split()
    final = [os.path.relpath(p, work) for p in glob.glob(work + "/pkg/**/*.py", recursive=True)
             + glob.glob(work + "/tests/**/*.py", recursive=True)]
    for n in set(names) | set(final):
        if not n.endswith(".py"):
            continue
        tgt = test if n.startswith("tests/") else prog if n.startswith("pkg/") else None
        if tgt is None:
            continue
        old = subprocess.run(["git", "-C", work, "show", f"HEAD:{n}"],
                             capture_output=True, text=True).stdout.splitlines()
        for l in old + lines_of(os.path.join(work, n)):
            if l.strip():
                tgt.add(l.strip())
    return prog, test


def segments(cmd):
    """Pipeline elements as (tokens, previous element's tokens in the same pipe).

    Split on unquoted ; & && || | and newline (shlex, so a quoted `\\|` stays inside a pattern).
    """
    try:
        lex = shlex.shlex(cmd.replace("\n", " ; "), posix=True, punctuation_chars=True)
        lex.whitespace_split = True
        toks = list(lex)
    except ValueError:
        toks = cmd.replace("\n", " ; ").split()
    out, cur, prev = [], [], None
    for t in toks + [";"]:
        if t in (";", "&&", "||", "&", "|"):
            if cur:
                out.append((cur, prev))
            prev = cur if (t == "|" and cur) else None
            cur = []
        else:
            cur.append(t)
    return out


def is_show(toks, prev):
    w = toks[0]
    if prev and prev[0] in ("pytest", "python", "python3", "uv"):
        return False  # filtering a test run's output
    if w in SHOW:
        return True
    if w == "sed":
        return "-n" in toks and "-i" not in toks
    if w in ("head", "tail"):
        return any(not t.startswith("-") and not t.isdigit() for t in toks[1:])
    return False


def grep_pattern(toks):
    if toks[0] not in ("grep", "egrep", "rg"):
        return None
    args, i = toks[1:], 0
    pats = []
    while i < len(args):
        a = args[i]
        if a in ("-e", "--regexp") and i + 1 < len(args):
            pats.append(args[i + 1]); i += 2; continue
        if a in ("-A", "-B", "-C", "-m", "-g", "--glob", "-t", "--include") and i + 1 < len(args):
            i += 2; continue
        if a.startswith("-"):
            i += 1; continue
        if not pats:
            return pats + [a]
        i += 1
    return pats or None


PFX = re.compile(r"^(?:(?P<path>[^\s:][^:]*?)[:-])?(?P<n>\d+)[:-](?P<text>.*)$", re.S)


def classify(text, prog, test, read_path=None):
    """Return counts of lines: program, test, other, over a tool_result text."""
    c = {"program": 0, "test": 0, "other": 0}
    if read_path is not None:
        k = "test" if "/tests/" in read_path else "program" if "/pkg/" in read_path else "other"
        c[k] = len(text.splitlines())
        return c
    cur = "other"
    for raw in text.splitlines():
        m = PFX.match(raw)
        path, body = (None, raw)
        if m and (m.group("path") or True):
            path, body = m.group("path"), m.group("text")
        s = body.strip()
        if path and (path.startswith("pkg/") or "/pkg/" in path):
            k = "program"
        elif path and (path.startswith("tests/") or "/tests/" in path):
            k = "test"
        elif not s:
            k = cur
        else:
            inp, int_ = raw.strip() in prog or s in prog, raw.strip() in test or s in test
            if inp and int_:
                k = cur if cur in ("program", "test") else "program"
            elif inp:
                k = "program"
            elif int_:
                k = "test"
            else:
                k = "other"
        c[k] += 1
        if k != "other":
            cur = k
    return c


def footprint(run):
    fs = glob.glob(os.path.expanduser(f"~/.claude/projects/*/{run['session_id']}.jsonl"))
    if len(fs) != 1:
        return {"transcript": "missing"}
    prog, test = line_sets(run["run_dir"])
    calls, results = {}, {}
    try:
        for l in open(fs[0]):
            d = json.loads(l)
            m = d.get("message")
            if not isinstance(m, dict) or not isinstance(m.get("content"), list):
                continue
            for b in m["content"]:
                if d["type"] == "assistant" and b.get("type") == "tool_use":
                    calls.setdefault(b["id"], b)
                elif d["type"] == "user" and b.get("type") == "tool_result":
                    c = b["content"]
                    if isinstance(c, list):
                        c = "\n".join(x.get("text", "") for x in c)
                    results[b["tool_use_id"]] = c
    except Exception as e:  # unparseable
        return {"transcript": f"unparseable: {e}"}
    tot = {"program": 0, "test": 0, "other": 0}
    pats, kinds = set(), {"Read": 0, "Grep": 0, "Bash": 0}
    for i, b in calls.items():
        inp, name = b["input"], b["name"]
        txt = results.get(i, "")
        if name == "Read":
            c = classify(txt, prog, test, read_path=inp["file_path"]); kinds["Read"] += 1
        elif name == "Grep":
            if inp.get("pattern"):
                pats.add(inp["pattern"])
            if inp.get("output_mode") == "content":
                c = classify(txt, prog, test); kinds["Grep"] += 1
            else:
                continue
        elif name == "Bash":
            segs = segments(inp["command"])
            for toks, prev in segs:
                p = grep_pattern(toks)
                if p:
                    pats.update(p)
            if any(is_show(t, p) for t, p in segs):
                c = classify(txt, prog, test); kinds["Bash"] += 1
            else:
                continue
        else:
            continue  # Edit / Write: confirmations, not reads
        for k in tot:
            tot[k] += c[k]
    return {"transcript": "ok", "program_lines": tot["program"], "test_lines": tot["test"],
            "other_lines": tot["other"], "all_lines": sum(tot.values()),
            "names_searched": len(pats), "patterns": sorted(pats), "show_calls": kinds}


def main():
    runs = []
    for pilot, (commit, path) in GIVENS.items():
        t = subprocess.run(["git", "-C", HERE, "show", f"{commit}:{path}"],
                           capture_output=True, text=True, check=True).stdout
        for l in t.splitlines():
            if l.strip():
                r = json.loads(l)
                f = footprint(r)
                runs.append({"pilot": pilot, "pair": r["pair"], "change": r["change"],
                             "side": r["side"], "rep": r["rep"], "run_id": r["run_id"],
                             "session_id": r["session_id"], **f})
    json.dump({"runs": runs}, open(os.path.join(HERE, "runs.tmp.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
