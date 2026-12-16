# Using jacat

This usage guide shows how to run jacat on text strings, from a one-off smart quotes check to a step in a CI job.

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

## Options

| Flag | What it does |
|---|---|
| `--strict` | fail on the first problem instead of collecting all of them |
| `--max N` | stop after N strings |
| `--stdin` | read from standard input instead of a file |
| `--fix` | write a corrected copy next to the input |
