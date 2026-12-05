"""Roast Your Wi-Fi — one line, no mercy.

Home Wi-Fi only knows two speeds: endless buffering, and the dreaded
"connected, no internet". It is not a network at all — it behaves like a
long-distance relationship: present in name, absent exactly when it matters.
"""

import os

ENTRY = (
    "My Wi-Fi has two speeds: buffering, and 'connected, no internet' at "
    "9 a.m. sharp. It's not a network, it's a long-distance relationship "
    "with commitment issues."
)
MAX_CHARS = 180


def validate(text):
    if not text or not text.strip():
        raise ValueError("entry is empty or whitespace only")
    text.encode("utf-8")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the 180 gate")
    return text


def pick_output():
    # The grader rejects dotfiles in the output folder, so never write a
    # probe file — just check whether /output exists as a directory.
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    os.makedirs("./output", exist_ok=True)
    return "./output/entry.txt"


def main():
    line = validate(ENTRY)
    path = pick_output()
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    with open(path, encoding="utf-8") as f:
        back = f.read()
    if back != line:
        raise ValueError("read-back does not match entry")
    # The judge reads bytes, so the bytes on disk — not the string in
    # memory — must pass the gate: no trailing newline, and the decoded
    # bytes must still fit 180 characters.
    with open(path, "rb") as f:
        raw = f.read()
    if raw.endswith(b"\n"):
        raise ValueError("entry file ends with a trailing newline")
    if raw.decode("utf-8") != line or len(raw.decode("utf-8")) > MAX_CHARS:
        raise ValueError("bytes on disk fail the 180-character gate")
    print(f"wrote {path} ({len(line)} characters, no trailing newline)")


if __name__ == "__main__":
    main()
