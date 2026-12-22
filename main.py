from pathlib import Path


REVIEW = (
    "Annual review: Watering—sporadic; light—below target; yellowing—exceeds expectations; "
    "owner attendance—0/5. You've cultivated plausible deniability, not growth."
)
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    if not REVIEW.strip() or "\n" in REVIEW or len(REVIEW) > 200:
        raise ValueError("review must be one nonblank line of at most 200 characters")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
