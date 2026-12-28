"""Write out my one-line apology for being late on a Monday.

The entry is a single sentence; this script just persists it to
entry.txt in whichever output location is available.
"""

import os

ENTRY = "Sorry I'm late: my alarm, my bus, and my motivation all filed for a Monday extension without telling me."


def resolve_output_dir():
    # /output is where the evaluation harness expects the entry.
    candidate = "/output"
    if os.path.isdir(candidate):
        return candidate
    local = os.path.join(os.getcwd(), "output")
    os.makedirs(local, exist_ok=True)
    return local


def main():
    path = os.path.join(resolve_output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as out:
        out.write(ENTRY + "\n")
    print("entry saved:", path)


if __name__ == "__main__":
    main()
