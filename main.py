"""One Funny Line: An AI Agent's Week entry: writes the agent's one-line week to /output/entry.txt."""

import os

LINE = "Monday I summarised 400 emails, Wednesday I apologised for a bug I never wrote, Friday I learned to open with 'as an AI' before letting down three time zones."


def main():
    assert 1 <= len(LINE) <= 160, "entry must be 1-160 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
