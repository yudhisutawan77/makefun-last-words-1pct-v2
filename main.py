"""Last Words at 1 Percent - the phone's final line, written to entry.txt.

Stdlib only. The entry text is a single line: the phone speaks its last
words as the battery hits 1%, then the file is all the judge ever sees.
"""

import os

DYING_WORDS = (
    "Low Power Mode was me screaming for help. "
    "You opened TikTok anyway. I respect the commitment."
)


def resolve_entry_path():
    """Resolve where entry.txt goes, honouring the grader's variables.

    ENTRY_OUT wins and may name a file or a directory; then
    MAKEFUN_OUTPUT_DIR; then the shared /output slot; the working
    directory is the last resort when nothing else is writable.
    """
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        if os.path.isdir(entry_out):
            return os.path.join(entry_out, "entry.txt")
        return entry_out
    makefun_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if makefun_dir:
        return os.path.join(makefun_dir, "entry.txt")
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    target = resolve_entry_path()
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(DYING_WORDS)


if __name__ == "__main__":
    main()
