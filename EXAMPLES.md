# jacat examples

Worked examples for jacat: each one shows a small input with a smart quotes problem and the exact report it produces.

## Example 1

```
$ jacat sample1.txt
jacat: string 1: fix (smart quotes)
```

Exit status: 1.

## Example 2

```
$ jacat sample2.txt
jacat: string 2: warn (smart quotes)
```

Exit status: 1.

## Example 3

```
$ jacat sample3.txt
jacat: string 3: ok (smart quotes)
```

Exit status: 0.

