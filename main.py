"""Writes the competition entry text to /output/entry.txt."""

import os

ENTRY = "The cron job that cleans up old sessions also cleans up the session table — it ran at 3 AM, deleted every active login, and logged 'cleanup complete' like it had done us a favour.\n"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
