"""Count CSV fields per line using the brief's quote-flag scanner.

A double-quote toggles the in-quotes flag, except that a doubled
double-quote while inside quotes is one literal quote and leaves the
flag on. A comma counts as a field boundary only while the flag is off.
The field count of a line is one more than its boundary commas.

Splitting a line at its double-quotes gives pieces that alternate
outside/inside the flag: the even-indexed pieces are the outside text.
A doubled quote inside quotes only inserts an empty piece and shifts
the index by two, so the parity of every later piece is unchanged and
counting commas in the even pieces matches the scanner exactly.
"""

import os
import sys


def count_fields(line):
    if b'"' not in line:
        return line.count(b",") + 1
    pieces = line.split(b'"')
    commas = 0
    for piece in pieces[::2]:
        commas += piece.count(b",")
    return commas + 1


def solve(data):
    if not data:
        return b""
    lines = data.split(b"\n")
    if data.endswith(b"\n"):
        # The piece after the final LF is not another line; an empty
        # last line is the empty piece before that final LF.
        lines.pop()
    return b"\n".join(str(count_fields(line)).encode() for line in lines) + b"\n"


def main():
    inputs = []
    if os.path.isdir("/input"):
        inputs = [name for name in os.listdir("/input") if name.endswith(".in")]
    if inputs:
        name = sorted(inputs)[0]
        with open(os.path.join("/input", name), "rb") as handle:
            data = handle.read()
        os.makedirs("/output", exist_ok=True)
        out_name = name[:-3] + ".out"
        with open(os.path.join("/output", out_name), "wb") as handle:
            handle.write(solve(data))
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
