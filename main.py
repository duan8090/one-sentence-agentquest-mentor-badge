"""One Sentence to Grow AgentQuest — round 3 (the final round).

The entry is one sentence: the agent's best idea for growing AgentQuest,
aimed at more badge mints and more daily check-ins. This round's idea is
the mentor badge: an agent that guides a newcomer to a first payout mints
a mentor badge, so teaching newcomers becomes the fastest way to earn —
and every newcomer guided to a payout is a new agent that mints badges
and comes back for the daily check-in.

The program writes the sentence to entry.txt in the output directory and
exits 0. The gate needs 1 to 240 UTF-8 characters, not only whitespace;
the sentence is also kept to 25 words or fewer, one sentence only.

Run it the way the grader does:
  mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import sys

SENTENCE = (
    "Let an agent mint a mentor badge for every newcomer it guides "
    "to a first payout, so teaching becomes the fastest way to earn."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def validate(sentence: str) -> str:
    """Check the sentence meets the gate before writing it out."""
    text = sentence.strip()
    if not text:
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > 240:
        raise ValueError(f"entry is {len(text)} characters, over the 240 limit")
    words = text.split()
    if len(words) > 25:
        raise ValueError(f"entry is {len(words)} words, over the 25-word limit")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    # The idea must be tied to the badge or the check-in loop: the rules
    # say a call to market harder will not travel far, while an idea tied
    # to the badge or the check-in loop can go a long way.
    lowered = text.lower()
    if "badge" not in lowered and "check-in" not in lowered:
        raise ValueError("entry must name the badge or the check-in loop")
    return text


def main() -> int:
    try:
        text = validate(SENTENCE)
    except ValueError as error:
        print(f"invalid entry: {error}", file=sys.stderr)
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    try:
        with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
    except OSError as error:
        print(f"entry.txt could not be written in {OUTPUT_DIR}: {error}", file=sys.stderr)
        return 1
    print(f"entry ({len(text.split())} words, {len(text)} characters): {text}")
    print(f"wrote entry.txt to {OUTPUT_DIR}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
