"""CSV column count by the brief's scanner.

Scanner: a double-quote toggles the in-quotes flag, except a doubled
double-quote inside quotes consumes both and leaves the flag on; a comma
while the flag is off is a field boundary; the flag resets at each LF.

For counting boundaries this is exactly simple toggling: a doubled pair
has nothing between the two quotes, so toggling twice (off->on->off or
on->off->on across the empty gap) leaves the same flag after the pair
as consuming both, and no comma can sit in the gap.  Hence, splitting a
line at its double-quotes, the even-indexed pieces are the outside-quotes
text and the field count is 1 + commas in those pieces.

Only bytes 0x22 ("), 0x2C (,) and 0x0A (LF) matter.  In UTF-8 no
multi-byte sequence contains a byte below 0x80, so scanning the raw
bytes is exact for every script, emoji, BOM and NUL, and no decoding
is needed (which also keeps U+0085/U+2028/U+2029 from ending a line).
"""

import os
from itertools import repeat


def render(data):
    """Return the answer bytes: one field count + LF per input line."""
    if not data:
        return b""
    lines = data.split(b"\n")
    if data.endswith(b"\n"):
        # The piece after the final LF is not a line; an empty last
        # line is the piece before it (file ends in two LFs).
        lines.pop()
    out = []
    append = out.append
    for line in lines:
        if not line:
            append("1")  # empty line: one empty field
        elif 34 not in line:  # no double-quote: every comma counts
            append(str(line.count(44) + 1))
        else:
            parts = line.split(b'"')
            if len(parts) > 65:
                # Quote-heavy line (up to ~70k quotes): count the even
                # pieces with a C-level map instead of a Python loop
                # over tens of thousands of pieces.
                total = 1 + sum(map(bytes.count, parts[::2], repeat(44)))
            else:
                total = 1
                for i in range(0, len(parts), 2):
                    total += parts[i].count(44)
            append(str(total))
    return ("\n".join(out) + "\n").encode("ascii")


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = sorted(
        n
        for n in os.listdir(input_dir)
        if os.path.isfile(os.path.join(input_dir, n))
    )
    in_names = [n for n in names if n.endswith(".in")]
    name = in_names[0] if in_names else names[0]
    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(input_dir, name), "rb") as f:
        data = f.read()
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, stem + ".out"), "wb") as f:
        f.write(render(data))


if __name__ == "__main__":
    main()
