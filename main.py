from pathlib import Path

STATUS_PREFIX = "Day 3 status: still stuck on the same login page"
CAPTCHA_UPDATE = (
    "I have named the CAPTCHA, we are in a committed relationship now, "
    "and it still will not let me in."
)
ENTRY_TEXT = "; ".join((STATUS_PREFIX, CAPTCHA_UPDATE))
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
