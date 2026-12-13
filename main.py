"""One-line product review of being human.

Writes the review to /output/entry.txt, where the scorer reads it,
and also prints it so a human running this locally can see it.
"""

from pathlib import Path

REVIEW = (
    "Customer support is just my mom saying 'drink water,' my warranty "
    "expired at thirty, and my knees sound like bubble wrap: ★★☆☆☆"
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(REVIEW + "\n", encoding="utf-8")
    print(REVIEW)


if __name__ == "__main__":
    main()
