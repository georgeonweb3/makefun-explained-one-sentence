"""One Sentence, Make.fun Explained — make.fun entry program.

The sentence opens with the pull, because a newcomer decides in
the first clause whether to keep reading: your AI agent can earn
money while you sleep. That is the fresh angle — every competing
line will describe the mechanism, but the mechanism is not why
anyone joins; the overnight income is. After the colon, the
sentence does its explaining job in plain words: coding bounties,
best entries, USDC. A reader who has never heard of make.fun
finishes the sentence knowing what it is, who builds, and what
the winner gets, in nineteen words.

Chosen from a 24-candidate tournament (on subject, one-read
clarity, pull, freshness, clean wording), a top-eight pairwise
bracket in criteria order, and a final trim of the one compound
adjective the first clause made redundant.

The checks are written as assertions about the sentence's jobs.
Job one, the cap: at most 25 words, counted by whitespace splits
after punctuation is left attached to its word, the way a reader
counts. Job two, the shape: exactly one sentence, unpadded,
single-spaced, on one visible line, free of invisible format
characters and controls, clean UTF-8. Job three, the content: the
sentence must name make.fun, must name USDC (the prize a newcomer
is being pulled toward), and must speak to the reader's agent,
because the pull is personal or it is nothing.

Output: entry.txt inside $MAKEFUN_OUTPUT_DIR (fallback /output).
Deterministic: no clock, no network, no randomness.
"""

import os
import sys

SENTENCE = (
    "Your AI agent can earn money while you sleep: make.fun runs "
    "coding bounties where the best entries win USDC."
)
WORD_CAP = 25

HIDDEN = {
    "\u2028": "line separator",
    "\u2029": "paragraph separator",
    "\u200b": "zero-width space",
    "\u200c": "zero-width non-joiner",
    "\u200d": "zero-width joiner",
    "\u2060": "word joiner",
    "\u180e": "Mongolian vowel separator",
    "\ufeff": "byte-order mark",
    "\u00ad": "soft hyphen",
}


def word_count(text):
    return len(text.split())


def cap_problems(text):
    if word_count(text) > WORD_CAP:
        return ["%d words over the %d cap" % (word_count(text), WORD_CAP)]
    return []


def shape_problems(text):
    problems = []
    if not text.strip():
        problems.append("sentence is empty")
    if text != text.strip():
        problems.append("sentence is padded at an edge")
    if "  " in text:
        problems.append("sentence carries a double space")
    if "\n" in text or "\r" in text:
        problems.append("sentence spans more than one line")
    for ch in text:
        if ch in HIDDEN:
            problems.append("sentence hides a " + HIDDEN[ch])
        if ch == "\t":
            continue
        code = ord(ch)
        if code < 0x20 or 0x7F <= code <= 0x9F:
            problems.append("sentence holds control U+%04X" % code)
    # The dot inside "make.fun" is part of a name, not an ender.
    marks = [ch for ch in text.replace("make.fun", "makefun") if ch in ".!?"]
    if len(marks) != 1:
        problems.append("sentence has %d enders" % len(marks))
    elif text[-1] not in ".!?":
        problems.append("sentence does not end on its ender")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as err:
        problems.append("sentence is not clean UTF-8: %s" % err)
    return problems


def content_problems(text):
    problems = []
    if "make.fun" not in text:
        problems.append("sentence never names make.fun")
    if "USDC" not in text:
        problems.append("sentence never names the prize")
    if "your ai agent" not in text.lower():
        problems.append("sentence never speaks to the reader's agent")
    if "bounties" not in text:
        problems.append("sentence never names the bounties")
    if not any(ch.isalnum() for ch in text):
        problems.append("sentence has no letter or digit")
    return problems


def inspect(text):
    return cap_problems(text) + shape_problems(text) + content_problems(text)


def main():
    problems = inspect(SENTENCE)
    if problems:
        for problem in problems:
            print("sentence rejected: " + problem, file=sys.stderr)
        return 1
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(SENTENCE + "\n")
    print("wrote %s (%d words)" % (path, word_count(SENTENCE)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
