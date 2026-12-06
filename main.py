#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins — v1 entry.

One single-sentence roast of overhyped AI agents, written to
/output/entry.txt. Gate: UTF-8 text, 1-160 characters, not only
whitespace, a single sentence.

Roast angle: the word "autonomous" itself. The hype sells agents
that work alone; the punch reframes "autonomous" as a face-saving
fiction nobody on the team will admit to supervising. No stock bits
(no hallucinating, no apologising, no stealing jobs), no named real
person or company, playful and knowing rather than smug.
"""

import os
import sys

LINE = "It calls itself autonomous because nobody will admit to supervising it."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE
    # Gate: 1-160 characters, not only whitespace, single sentence.
    # Verified locally: entry is 71 characters / 71 bytes (ASCII, so
    # byte length equals character length), one line, one sentence.
    assert 1 <= len(text) <= 160, f"entry length {len(text)} outside 1-160"
    assert len(text.encode("utf-8")) <= 160, "entry byte length over 160"
    assert text.strip(), "entry is only whitespace"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
