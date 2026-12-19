"""jacat: smart quotes.

Checks lines of text for curly quotes, odd Unicode whitespace and
non-normalised forms. Each non-empty line is one string.

>>> check("plain 'text'")[0]
'ok'
>>> check("say \\u201chi\\u201d")
('fix', 'smart quotes found: 2', 'say "hi"')
>>> check("a\\u00a0b")[0]
'fix'
>>> check('He said "hi')[0]
'warn'
>>> check("cafe\\u0301")[2] == "caf\\u00e9"
True
>>> run([])
2
"""
import sys
import unicodedata

VERSION = "0.3.6"

QUOTES = {"‘": "'", "’": "'", "‚": "'", "‛": "'",
          "“": '"', "”": '"', "„": '"', "‟": '"'}


def check(s):
    """Return (status, note, fixed_text) for one string."""
    fixed = s
    notes = []
    if any(unicodedata.category(c) == "Zs" and c != " " for c in s):
        fixed = "".join(" " if unicodedata.category(c) == "Zs" else c for c in fixed)
        notes.append("whitespace includes more than space and tab in Unicode")
    n = sum(c in QUOTES for c in fixed)
    if n:
        fixed = "".join(QUOTES.get(c, c) for c in fixed)
        notes.append("smart quotes found: %d" % n)
    nfc = unicodedata.normalize("NFC", fixed)
    if nfc != fixed:
        fixed = nfc
        notes.append("Unicode normalization (NFC vs NFD) changes byte-level comparisons")
    if notes:
        return "fix", "; ".join(notes), fixed
    if fixed.count('"') % 2:
        return "warn", "unbalanced double quote", fixed
    return "ok", "no problems found", fixed


def run(argv):
    """Check the inputs named in argv and return an exit code."""
    strict = fix = stdin = False
    limit, files, i = None, [], 0
    while i < len(argv):
        a = argv[i]
        if a == "--strict":
            strict = True
        elif a == "--fix":
            fix = True
        elif a in ("--stdin", "-"):
            stdin = True
        elif a == "--max":
            i += 1
            if i >= len(argv) or not argv[i].isdigit() or int(argv[i]) < 1:
                print("jacat: --max needs a positive integer", file=sys.stderr)
                return 2
            limit = int(argv[i])
        elif a.startswith("--"):
            print("jacat: unknown flag " + a, file=sys.stderr)
            return 2
        else:
            files.append(a)
        i += 1
    if not files and not stdin:
        print("usage: jacat FILE", file=sys.stderr)
        return 2
    try:
        text = sys.stdin.read() if stdin else open(files[0], encoding="utf-8").read()
    except (OSError, UnicodeDecodeError):
        print("jacat: cannot read " + ("stdin" if stdin else files[0]), file=sys.stderr)
        return 2
    lines = [l for l in text.splitlines() if l.strip()]
    code, out = 0, []
    for n, line in enumerate(lines[:limit], 1):
        status, note, fixed = check(line)
        out.append(fixed)
        print("jacat: string %d: %s - %s" % (n, status, note))
        if status != "ok":
            code = 1
            if strict:
                break
    if fix:
        data = "\n".join(out) + "\n"
        if stdin:
            sys.stdout.write(data)
        else:
            with open(files[0] + ".fixed", "w", encoding="utf-8") as f:
                f.write(data)
    return code


if __name__ == "__main__":
    sys.exit(run(sys.argv[1:]))
