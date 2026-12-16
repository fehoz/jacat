# jacat

jacat checks text strings for smart quotes problems and prints a short, stable report you can diff in CI.

jacat: compact text utility for smart quotes (python)


## Documentation

- [Usage guide](./USAGE.md): commands, flags and exit codes
- [Design notes](./DESIGN.md): scope and the decisions behind the output format
- [FAQ](./FAQ.md): common questions about smart quotes
- [Changelog](./CHANGELOG.md): what changed in each release
- [Examples](./EXAMPLES.md): sample inputs and the reports they produce
- [Releases](https://github.com/fehoz/jacat/releases) and [wiki](https://github.com/fehoz/jacat/wiki)

## Why

The tool exists because whitespace includes more than space and tab in Unicode. A related trap is that grapheme clusters, not code points, are what users see as characters.

## Usage

```sh
python -m jacat input.txt
```

Or from code:

```python
from main import run

status = run(["--fix", "data.text"])
print(status)
```

Exit status is 0 when every string passes, 1 when something needs attention, 2 on bad input.

## Edge cases it handles

- The longest common subsequence is quadratic in time without pruning.
- Case folding is not the same as lowercasing for some scripts.
- A similarity ratio needs a stated denominator to be comparable.

## Install

```sh
pip install git+https://github.com/fehoz/jacat
```

No runtime dependencies. Tested with Python 3.10+.

## Options

| Flag | What it does |
|---|---|
| `--strict` | fail on the first problem instead of collecting all of them |
| `--max N` | stop after N strings |
| `--stdin` | read from standard input instead of a file |
| `--fix` | write a corrected copy next to the input |

## Limitations

It favours predictable behaviour over speed on pathological inputs.

## Contributing

Issues with a minimal failing input are the most useful kind of report.

## Background

Whitespace includes more than space and tab in Unicode. Grapheme clusters, not code points, are what users see as characters. The longest common subsequence is quadratic in time without pruning. Case folding is not the same as lowercasing for some scripts. A similarity ratio needs a stated denominator to be comparable. Unicode normalization (NFC vs NFD) changes byte-level comparisons.

## Example report

```
jacat: string 1: fix - whitespace includes more than space and tab in Unicode
jacat: string 2: ok - grapheme clusters, not code points, are what users see as ch
jacat: string 3: warn - the longest common subsequence is quadratic in time without 
jacat: string 4: fix - case folding is not the same as lowercasing for some scripts
jacat: string 5: warn - a similarity ratio needs a stated denominator to be comparab
jacat: string 6: warn - Unicode normalization (NFC vs NFD) changes byte-level compar
jacat: string 7: ok - whitespace includes more than space and tab in Unicode
jacat: string 8: warn - grapheme clusters, not code points, are what users see as ch
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Defaults are strict; flags relax them. Findings are sorted so output is stable. Errors go to stderr and findings to stdout.

## Changelog

- 0.1.0: first release.
