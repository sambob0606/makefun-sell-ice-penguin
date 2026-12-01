from pathlib import Path

LINE = "Skip the pebble, sir: offer her this cube and you're not just proposing, you're the only penguin bringing his own real estate."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
