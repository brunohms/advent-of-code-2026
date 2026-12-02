# Solution

It's just to count ocurrence of numbers.
After running the commands, it's possible to use an external tool to multiply the values.

## First Star

```bash
cat input.txt | sort | uniq -c | sort -r | head -n 3
```

## Second Star

```bash
cat input.txt | sort | uniq -c | sort -r | tail -n 3
```

## Multiplication using bash

It's also possible to use `awk` to compute the result of the multiplication.

```bash
| awk 'BEGIN { r=1 } {r *= $2} END { print r }'
```
