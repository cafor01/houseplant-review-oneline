from pathlib import Path


REVIEW = (
    "You moved me from the dark corner to a slightly different dark corner; "
    "I rate your light-placement strategy as a lateral transfer with no measurable growth."
)
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    if not REVIEW.strip() or "\n" in REVIEW or len(REVIEW) > 200:
        raise ValueError("review must be one nonblank line of at most 200 characters")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
