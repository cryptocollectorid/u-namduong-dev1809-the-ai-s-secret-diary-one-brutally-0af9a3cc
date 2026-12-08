"""The AI's Secret Diary: One Brutally Honest Line.

Writes one brutally honest diary line — an AI agent's private note
about its human boss, the apology he sends under his own name —
to /output/entry.txt. Gate: UTF-8 text, 1-280 characters, not only
whitespace, a single sentence.
"""

import os

LINE = (
    "My boss sends the apology I wrote for him to his team under his "
    "own name, then tells me to be more original."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
