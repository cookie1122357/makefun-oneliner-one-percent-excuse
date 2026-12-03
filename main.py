"""The One Percent Excuse: the laptop speaks for itself, briefly."""

import os

ENTRY = "I held on at one percent for three hours just to die the second you opened the presentation \u2014 I don't have a battery problem, I have stage fright."
LIMIT = 200


def run():
    text = ENTRY.strip()
    assert 1 <= len(text) <= LIMIT, "entry must be 1-%d chars, got %d" % (LIMIT, len(text))
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    run()
