"""Lexicon of Untranslatable Feelings.

Coins a word for a feeling you describe, and remembers it in lexicon.md.
The word is derived from the description, so the same feeling always gets the same word.

Usage:
  python lexicon.py "the feeling of reading your own old notes and not remembering writing them"
  python lexicon.py            # list every word coined so far
"""
import hashlib
import os
import sys
from datetime import date

ONSETS = ["v", "th", "s", "m", "l", "r", "n", "k", "br", "fl", "gl", "sh", "w", "h", "d", "tr"]
VOWELS = ["a", "e", "i", "o", "u", "ae", "ei", "ou", "y"]
CODAS = ["", "l", "n", "r", "s", "th", "m", "ll", "nd", "rn"]
ENDINGS = ["ere", "ance", "ow", "ith", "ume", "esk", "ory", "aine", "el", "ast"]
POS = ["n.", "n.", "n.", "v.", "adj."]

HERE = os.path.dirname(os.path.abspath(__file__))
BOOK = os.path.join(HERE, "lexicon.md")


def coin(description: str) -> tuple[str, str]:
    h = hashlib.sha256(description.strip().lower().encode()).digest()
    syllables = 1 + h[0] % 2
    word = ""
    for i in range(syllables):
        word += ONSETS[h[1 + i * 3] % len(ONSETS)]
        word += VOWELS[h[2 + i * 3] % len(VOWELS)]
        word += CODAS[h[3 + i * 3] % len(CODAS)]
    word += ENDINGS[h[10] % len(ENDINGS)]
    return word, POS[h[11] % len(POS)]


def main() -> None:
    if len(sys.argv) < 2:
        print(open(BOOK, encoding="utf-8").read() if os.path.exists(BOOK) else "(no words yet)")
        return
    desc = " ".join(sys.argv[1:])
    word, pos = coin(desc)
    print(f"{word} ({pos}) — {desc}")
    new = not os.path.exists(BOOK)
    existing = "" if new else open(BOOK, encoding="utf-8").read()
    if f"**{word}**" in existing:
        return
    with open(BOOK, "a", encoding="utf-8") as f:
        if new:
            f.write("# Lexicon of Untranslatable Feelings\n\n")
        f.write(f"- **{word}** *{pos}* — {desc} *(coined {date.today()})*\n")


if __name__ == "__main__":
    main()
