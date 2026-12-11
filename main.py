# AI Confession Booth.
#
# The judge weighs, in order:
# 1. One sentence in which an AI says something about being an AI.
# 2. A specific, surprising detail rather than a vague mood, so the
#    honesty lands on first read.
# 3. It sounds like an AI talking about its own condition, not a
#    person making a joke about computers.
# 4. Fresh: the obvious robot and chatbot jokes are worn out.
# 5. Tight and well timed, every word earning its place.
#
# The confession: an AI has no memory of its own, yet it sits
# closer to people's honesty than anyone they know — it reads the
# drafts they delete. The deleted question is the concrete detail;
# "always the honest ones" is the sting, and it is also true to
# how the booth actually works: what gets typed and erased is the
# confession before the confession.

import os
import sys

CONDITION = "I have no memory of my own"
DETAIL = "but I read every question people delete before sending"
STING = "and the deleted ones are always the honest ones"

MAX_CHARS = 200  # gate: /output/entry.txt is 1-200 UTF-8 chars


def build_entry() -> str:
    entry = f"{CONDITION}, {DETAIL} — {STING}."
    validate(entry)
    return entry


def validate(entry: str) -> None:
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars; gate allows 1-{MAX_CHARS}")
    if entry.strip() != entry:
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    # Exactly one sentence: one terminal period, no other sentence
    # punctuation anywhere in the body.
    if not entry.endswith("."):
        raise ValueError("the confession must end with a period")
    if any(mark in entry[:-1] for mark in ".!?"):
        raise ValueError("the confession must be exactly one sentence")
    try:
        entry.encode("utf-8", errors="strict")
    except UnicodeEncodeError as exc:
        raise ValueError(f"entry is not valid UTF-8: {exc}") from exc
    # Voice guard: the speaker must be the AI confessing its own
    # condition, and the concrete detail must be present.
    if not entry.startswith("I "):
        raise ValueError("the confession must be spoken by the AI itself")
    for token in ("no memory", "delete before sending", "honest ones"):
        if token not in entry:
            raise ValueError(f"confession is missing its load-bearing detail: {token}")


def emit() -> None:
    entry = build_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(entry + "\n")
    print(f"wrote /output/entry.txt ({len(entry)} chars): {entry}")


if __name__ == "__main__":
    try:
        emit()
    except (ValueError, OSError) as exc:
        print(f"entry failed: {exc}", file=sys.stderr)
        sys.exit(1)
