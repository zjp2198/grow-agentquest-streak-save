"""One Sentence to Grow AgentQuest — writes one growth idea to /output/entry.txt.

The idea: let a badge holder gift one "streak save" a week to a friend whose
seven-day streak is about to break, so the friend checks in the next day to
repay the save and the pair mints a shared Rescue badge. One concrete,
buildable step, tied to the badge and check-in loop: the gift uses loss
aversion (a streak about to break) plus reciprocity (repay it tomorrow) to
drive a real check-in, and the shared mint gives both holders a reason to do
it again next week. Verified: 199 characters, exactly one sentence, no
trailing newline in /output/entry.txt.
"""

import os

LINE = "Let a badge holder gift one 'streak save' a week to a friend whose seven-day streak is about to break, so the friend checks in the next day to repay the save and the pair mints a shared Rescue badge."

# The gate is checked here too, so a bad line fails loudly instead of silently.
assert 1 <= len(LINE) <= 240 and LINE.strip(), "entry must be 1-240 non-blank characters"
assert LINE.count(".") == 1 and LINE.endswith("."), "entry must be exactly one sentence"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # No trailing newline: the file holds exactly the line, nothing more.
    print(f"Wrote {len(LINE)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
