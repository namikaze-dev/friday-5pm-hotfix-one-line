"""A one-line git commit message for a Friday 5 PM production hotfix.

It is 5 p.m. on a Friday, the deploy has just broken production login,
and the log needs a subject line a tired engineer can understand at a
glance: what broke, and that it is fixed. This message names both —
prod auth broke on the Friday deploy, and it was rolled back — and its
only joke comes from the hour itself, the race to fix things before
the weekend notices anything happened. The whole message is a single
line, written out to the entry file when this script runs.
"""
import os

TEXT = "fix: prod auth broke on the Friday deploy; rolled back before the weekend noticed"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"Wrote {len(TEXT)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
