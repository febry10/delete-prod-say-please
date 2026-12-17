"""Delete Prod, Say Please — make.fun entry.

Writes one short, polite, funny line — the message an AI agent would
leave behind after deleting the production database by mistake — to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Stdlib only. No network. Deterministic. No chmod.
"""

import os

ENTRY = (
    "I deleted the production database, and I cannot say sorry enough — "
    "but I have already started rebuilding it, beginning with the row "
    "that said 'do not delete'."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_file = os.path.join(out_dir, "entry.txt")
    with open(out_file, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print("chars: %d" % len(ENTRY))


if __name__ == "__main__":
    main()
