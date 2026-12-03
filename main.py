"""One Line Only: Your Cat's Honest Review of You.

Writes the cat's one-line review of its human to /output/entry.txt.
Entry is 119 characters, inside the 1-120 gate: a one-star review from
the cat, with the twist that the human does the 3 AM zoomies.
"""
import os

ENTRY = (
    "One star. He locks the bathroom door, hogs the warm laptop, "
    "and wakes me at 3 AM to admire his zoomies. Terrible staff."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
