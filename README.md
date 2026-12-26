# diff-file-tally

Count added and removed lines per destination in ordinary Git text diffs. Binary files and quoted paths are skipped.

Requires Python 3.10+ and uses only the standard library. Reads one UTF-8 file or standard input into memory. No network requests or input file changes.

## Try it

```sh
python3 main.py example.txt
python3 main.py < example.txt
```

### Sample input

```text
diff --git a/x b/x
--- a/x
+++ b/x
@@ -1 +1,2 @@
-old
+new
+more
```

### JSON output

```json
{
  "x": {
    "added": 2,
    "removed": 1
  }
}
```

Run the tests from this directory with `python3 -m unittest`. Use `python3 main.py --help` for CLI options.
