"""Laugh-off one-liner: a savings account and a houseplant race to give up first."""
import os, sys
ENTRY = "My savings account and my houseplant are competing to see which one gives up on me first."
MAX_LEN = 200
REQUIRED_PARTS = ("savings account", "houseplant", "gives up on me first")
REQUIRED_ENDING = "."
EXPECTED = (ENTRY + "\n").encode("utf-8")
def reject(message):
    print(f"rejected: {message}", file=sys.stderr)
    raise SystemExit(1)
def validate_shape(line):
    """Check the one-liner fits the gate shape."""
    if line.strip() == "": reject("one-liner is blank")
    if line != line.strip(): reject("one-liner carries edge whitespace")
    if "  " in line: reject("one-liner carries a double space")
    if len(line) > MAX_LEN: reject(f"one-liner runs past {MAX_LEN} characters")
    if any(ord(ch) < 32 for ch in line): reject("one-liner carries a control character")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        reject("one-liner is not encodable as UTF-8")
def validate_voice(line):
    """Check the joke keeps both racers and its closing twist."""
    for part in REQUIRED_PARTS:
        if part not in line: reject(f"one-liner must keep {part}")
    if not line.endswith(REQUIRED_ENDING): reject("one-liner must close with a period")
def check_entry(line):
    """Run every one-liner check in order."""
    validate_shape(line)
    validate_voice(line)
def emit(path):
    with open(path, "wb") as fh:
        fh.write(EXPECTED)
def confirm(path):
    with open(path, "rb") as fh:
        if fh.read() != EXPECTED: reject("written bytes differ from entry")
def main():
    check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    emit(path); confirm(path)
if __name__ == "__main__":
    main()
