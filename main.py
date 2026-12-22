"""Write the printer's one-line excuse to /output/entry.txt.

The competition gate accepts UTF-8 text of 1 to 160 characters that is not
only white space, so this program validates the single line, writes it
atomically, and reads it back to prove the file kept what was written.
"""
import os

LINE = "41,207 was a coupon for socks. 41,208 was your resignation letter, unsent. 41,209 was your boarding pass. I ate page 2. I read it first. You're not going."
LIMIT = 160
OUT_PATH = "/output/entry.txt"


def validate(line):
    """Return the line if it fits the gate, else raise."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not line.strip():
        raise ValueError("entry must not be blank")
    if len(line) > LIMIT:
        raise ValueError("entry is %d characters; the gate allows %d" % (len(line), LIMIT))
    return line


def write_entry(line, out_path=OUT_PATH):
    body = validate(line)
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    tmp_path = out_path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as handle:
        handle.write(body)
    os.replace(tmp_path, out_path)
    with open(out_path, encoding="utf-8") as handle:
        kept = handle.read()
    if kept != body:
        raise IOError("entry.txt did not keep what was written")
    return kept


if __name__ == "__main__":
    write_entry(LINE)
