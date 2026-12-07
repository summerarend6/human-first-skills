"""Measure reading level and section length for Markdown skill files.

Usage:
    PYTHONDONTWRITEBYTECODE=1 python3 readability.py FILE [FILE ...]

The reading level is a Flesch-Kincaid grade. Sentences split only at . ! or ?.
Headings, HTML comments, metadata at the top of the file, file names, and inline code are left out.
The script estimates word sounds with a simple rule, so treat each grade as
approximate, within about half a grade.

Length reports words per ``## `` section and per numbered step. Steps are lines
starting with ``1. ``, ``2. ``, and so on. It marks a step, or a section with no
numbered steps, above 150 words.
"""

from __future__ import annotations

import pathlib
import re
import sys


def syllables(word: str) -> int:
    word = re.sub(r"[^a-z]", "", word.lower())
    if not word:
        return 0
    if len(word) <= 3:
        return 1
    word = re.sub(r"(?:[^laeiouy]es|ed|[^laeiouy]e)$", "", word)
    word = re.sub(r"^y", "", word)
    return max(1, len(re.findall(r"[aeiouy]{1,2}", word)))


def clean(text: str) -> str:
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
    text = re.sub(r"^\s*```.*$", "", text, flags=re.M)
    text = re.sub(r"`[^`\n]*`", "", text)
    text = re.sub(r"^\s*#.*$", "", text, flags=re.M)
    text = re.sub(r"^\s*\|[-| :]+\|\s*$", "", text, flags=re.M)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    return re.sub(r"[*_>|]", " ", text)


def words(text: str) -> list[str]:
    return re.findall(r"[A-Za-z][A-Za-z'’-]*", text)


def grade(text: str) -> tuple[float | None, int]:
    text = clean(text)
    sentences = [
        sentence
        for sentence in re.split(r"(?<=[.!?])[\"”')]*\s+", text)
        if re.search(r"[A-Za-z]", sentence)
    ]
    word_list = words(text)
    if not word_list or not sentences:
        return None, 0
    syllable_count = sum(syllables(word) for word in word_list)
    value = 0.39 * len(word_list) / len(sentences)
    value += 11.8 * syllable_count / len(word_list) - 15.59
    return round(value, 1), len(word_list)


def sections(text: str) -> list[tuple[str, int, bool]]:
    """Return section and numbered-step word counts."""
    body = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    blocks = [block for block in re.split(r"\n(?=## )", body) if block.startswith("## ")]
    if not blocks:
        blocks = ["## (whole file)\n" + body]

    result: list[tuple[str, int, bool]] = []
    for block in blocks:
        title = block.splitlines()[0][3:].strip()
        steps = re.split(r"\n(?=\d+\. )", block)[1:]
        result.append((title, len(words(clean(block))), bool(steps)))
        for step in steps:
            label = step.split("\n")[0][:80]
            result.append((" step: " + label, len(words(clean(step))), False))
    return result


def main(paths: list[str]) -> None:
    for raw_path in paths:
        path = pathlib.Path(raw_path)
        text = path.read_text(encoding="utf-8")
        reading_grade, word_count = grade(text)
        print(f"{path}\n grade {reading_grade}, {word_count} words")
        for title, count, has_steps in sections(text):
            flag = " (over 150)" if count > 150 and not has_steps else ""
            print(f" {count:4} words {title}{flag}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main(sys.argv[1:])
