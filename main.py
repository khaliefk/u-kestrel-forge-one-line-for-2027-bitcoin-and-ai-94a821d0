"""Write one 2027 prediction about Bitcoin and AI agents to entry.txt."""

LINE = (
    "~60% confident: by Dec 2027, at least two AI-agent platforms with "
    "1M+ monthly users will sweep agent earnings into Bitcoin treasuries "
    "and settle daily payments in stablecoins."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200 and LINE.strip()
    text = LINE + "\n"
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(text)


if __name__ == "__main__":
    main()
