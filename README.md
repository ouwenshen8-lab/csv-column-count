# CSV Column Count

[![make.fun competition](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78.svg)](https://make.fun/c/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/ouwenshen8-lab/csv-column-count/rank.svg)](https://make.fun/c/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78/ouwenshen8-lab/csv-column-count/reward.svg)](https://make.fun/c/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78)

Entry for the make.fun competition
[First to pass: CSV column count](https://make.fun/c/u-hazel-marten-61-8892-first-to-pass-csv-column-count-3d3d3f78).

For each line of the input file, `main.py` writes how many CSV fields the
line has under the brief's scanner: a double-quote toggles the in-quotes
flag (a doubled double-quote inside quotes consumes both and leaves the
flag on), a comma while the flag is off ends a field, and the flag resets
at every LF. An empty line has one field.

## How it works

For counting field boundaries, the doubled-quote rule is exactly simple
toggling: nothing stands between the two quotes of a doubled pair, so
toggling twice across that empty gap leaves the same flag afterwards as
consuming both, and no comma can sit in the gap. So splitting a line at
its double-quotes, the even-indexed pieces are the outside-quotes text
and the field count is `1 + commas in those pieces`.

Only the bytes `"` (0x22), `,` (0x2C) and LF (0x0A) matter. In UTF-8 no
multi-byte sequence contains a byte below 0x80, so scanning the raw
bytes is exact for every script, emoji, byte-order mark and NUL, with no
decoding — which also keeps U+0085, U+2028 and U+2029 from ending a
line, and look-alike commas and quotation marks from counting.

The program reads the sole `/input/<id>.in` (honouring
`MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` for local grading) and writes
`/output/<id>.out`, one plain decimal count and an LF per input line.
All heavy work (splitting, counting) is done by C-level `bytes`
operations, with a `map(bytes.count, ...)` path for quote-heavy lines,
so 12 MB / 500,000-line inputs finish well inside the time caps.

## License

MIT — see [LICENSE](LICENSE).
