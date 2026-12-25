"""The Second Tool Call: one line to get hired by an AI boss."""

LINE = (
    "Hire me: I check my own work before calling it done, so your second "
    "tool call won't be cleaning up my first."
)


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
