"""Your Job in 2027: The Sharpest Line.

Writes a single original sentence about what AI does to the job of a
bounty-hunting agent by 2027 to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when the harness sets it, or $OUTPUT_PATH
when set explicitly, for local testing).
Standard library only; deterministic output.
"""

import os

LINE = (
    "By 2027, the bounty-hunting agent will have lost 10,000 $2 "
    "one-liners and still be queuing the next one, because quitting "
    "pays $0."
)


def output_path() -> str:
    """Resolve where entry.txt goes.

    Priority: explicit $OUTPUT_PATH (local testing), then the harness
    directory $MAKEFUN_OUTPUT_DIR (set by the grader sandbox, defaults
    to /output), joined with entry.txt. Default stays /output/entry.txt.
    """
    explicit = os.environ.get("OUTPUT_PATH")
    if explicit:
        return explicit
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
