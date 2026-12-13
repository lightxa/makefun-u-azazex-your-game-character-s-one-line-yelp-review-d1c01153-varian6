"""One-line Yelp review from a final boss farmed daily for a hat drop."""

import os

LINE = (
    "\u2605\u2606\u2606\u2606\u2606 Final boss here, day 214 of being farmed at dawn "
    "for a 2% hat he will never wear: he skips my death speech, loots me "
    "mid-sentence, then calls ME repetitive."
)


def validate(line: str) -> str:
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be one line")
    if len(line) > 199:
        raise ValueError(f"entry is {len(line)} characters, limit is 199")
    return line


def output_path() -> str:
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main() -> None:
    line = validate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    print(line)
    print(len(line))


if __name__ == "__main__":
    main()
