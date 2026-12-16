"""The bed speaks for itself.

Writes exactly one funny line to /output/entry.txt: the excuse the bed
gave this morning for not letting its owner get up, told in the bed's
own voice. The gate accepts UTF-8 text of 1 to 280 characters, so the
line is validated before it is written.
"""

OUTPUT_PATH = "/output/entry.txt"

# The bed is not sorry. Five alarms were an act of war, the pillow was
# bribable, and snooze has been promoted beyond its qualifications.
LINE = (
    "You set five alarms to escape me, so I bribed your pillow with "
    "last night's drool and promoted snooze to hostage negotiator."
)


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it would fail the gate."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if line != line.strip():
        raise ValueError("entry must not carry leading or trailing space")
    if "\n" in line or "\r" in line or "\t" in line:
        raise ValueError("entry must be a single line with no tabs")
    if len(line) > 280:
        raise ValueError(f"entry is {len(line)} characters, over the 280 cap")
    if "http://" in line or "https://" in line or "www." in line:
        raise ValueError("entry must not contain a link")
    return line


def main() -> None:
    text = validate(LINE)
    # The grader provides /output; write the file inside it and leave
    # the directory itself exactly as it was handed over.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
