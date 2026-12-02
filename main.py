#!/usr/bin/env python3
"""One line, at most 280 characters: the funniest one-line excuse for replying k to a three-paragraph message.

The program writes exactly that text and nothing else to /output/entry.txt.
Standard library only, no network, deterministic.
"""

import os

TEXT = "I read all three paragraphs twice, wrote a reply so heartfelt it needed a second draft, and my phone — loyal coward that it is — ate the whole thing and left you k as the ransom note."


def main():
    assert 1 <= len(TEXT) <= 280, len(TEXT)
    assert TEXT == TEXT.strip()
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
