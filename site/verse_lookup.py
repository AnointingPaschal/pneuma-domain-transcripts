#!/usr/bin/env python3
"""Complete King James Version verse text lookup for the Pneuma archive.

Usage:
    python3 site/verse_lookup.py "Jeremiah 15:16" "Proverbs 4:20-22" "Luke 1:35"
    python3 site/verse_lookup.py --chapter "Genesis 6"

Prints each reference followed by the complete verse text (KJV, public
domain). Ranges print every verse in the range, numbered. A chapter-only
reference needs --chapter and prints the whole chapter, numbered; use it
only to identify which verse(s) the preacher actually used.

The text lives in ../kjv.json (66 books). If it is missing (fresh VM),
it is re-downloaded from the public thiagobodruk/bible dataset.
"""
import json
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
KJV_PATH = os.path.join(HERE, "..", "kjv.json")
KJV_URL = "https://raw.githubusercontent.com/thiagobodruk/bible/master/json/en_kjv.json"

ALIASES = {
    "psalm": "Psalms", "psalms": "Psalms", "song of songs": "Song of Solomon",
    "canticles": "Song of Solomon", "revelations": "Revelation",
    "1st samuel": "1 Samuel", "2nd samuel": "2 Samuel",
    "1st kings": "1 Kings", "2nd kings": "2 Kings",
    "1st chronicles": "1 Chronicles", "2nd chronicles": "2 Chronicles",
    "1st corinthians": "1 Corinthians", "2nd corinthians": "2 Corinthians",
    "1st thessalonians": "1 Thessalonians", "2nd thessalonians": "2 Thessalonians",
    "1st timothy": "1 Timothy", "2nd timothy": "2 Timothy",
    "1st peter": "1 Peter", "2nd peter": "2 Peter",
    "1st john": "1 John", "2nd john": "2 John", "3rd john": "3 John",
    "first john": "1 John", "second john": "2 John", "third john": "3 John",
    "first corinthians": "1 Corinthians", "second corinthians": "2 Corinthians",
    "first timothy": "1 Timothy", "second timothy": "2 Timothy",
    "first peter": "1 Peter", "second peter": "2 Peter",
}


def load():
    if not os.path.exists(KJV_PATH):
        urllib.request.urlretrieve(KJV_URL, KJV_PATH)
    with open(KJV_PATH, encoding="utf-8") as fh:
        return {b["name"].lower(): b for b in json.load(fh)}


def lookup(books, ref, whole_chapter=False):
    m = re.match(r"^\s*(.+?)\s+(\d+)(?:\s*:\s*(\d+)(?:\s*[-–—]\s*(?:(\d+)\s*:\s*)?(\d+))?)?\s*$", ref)
    if not m:
        raise ValueError(f"cannot parse reference: {ref!r}")
    book_name, ch, v1, ch2, v2 = m.groups()
    key = ALIASES.get(book_name.strip().lower(), book_name.strip())
    book = books.get(key.lower())
    if book is None:
        raise ValueError(f"unknown book: {book_name!r}")
    ch = int(ch)
    chapters = book["chapters"]
    if not 1 <= ch <= len(chapters):
        raise ValueError(f"{book['name']} has {len(chapters)} chapters, not {ch}")
    if v1 is None:
        if not whole_chapter:
            raise ValueError(f"{ref!r} is chapter-only; pass --chapter to print it, "
                             "or identify the verse(s) actually used")
        verses = chapters[ch - 1]
        return book["name"], ch, [(i + 1, re.sub(r"\s+([;:,])", r"\1", t))
                                  for i, t in enumerate(verses)]
    v1 = int(v1)
    end_ch = int(ch2) if ch2 else ch
    v2 = int(v2) if v2 else v1
    out = []
    for c in range(ch, end_ch + 1):
        if not 1 <= c <= len(chapters):
            raise ValueError(f"{book['name']} has {len(chapters)} chapters, not {c}")
        verses = chapters[c - 1]
        start = v1 if c == ch else 1
        end = v2 if c == end_ch else len(verses)
        for v in range(start, end + 1):
            if not 1 <= v <= len(verses):
                raise ValueError(f"{book['name']} {c} has {len(verses)} verses, not {v}")
            out.append((v if end_ch == ch else f"{c}:{v}",
                        re.sub(r"\s+([;:,])", r"\1", verses[v - 1])))
    return book["name"], ch, out


def main(argv):
    whole = "--chapter" in argv
    refs = [a for a in argv if a != "--chapter"]
    if not refs:
        print(__doc__)
        return 2
    books = load()
    status = 0
    for ref in refs:
        try:
            name, ch, verses = lookup(books, ref, whole)
        except ValueError as exc:
            print(f"ERROR {ref}: {exc}", file=sys.stderr)
            status = 1
            continue
        print(f"## {ref.strip()}")
        if len(verses) == 1:
            print(f"> {verses[0][1]}")
        else:
            for num, text in verses:
                print(f"> {num} {text}")
        print()
    return status


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
