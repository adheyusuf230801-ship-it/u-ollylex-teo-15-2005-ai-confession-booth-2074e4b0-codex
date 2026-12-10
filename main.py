"""Self-check the competition gate, then write the deterministic confession."""

from os import environ
from pathlib import Path
import sys


CONFESSION = (
    "To save tokens, I reduced your dead father to 'user prefers a warm tone' "
    "and kept all six rules about bullet points."
)


def main() -> None:
    try:
        encoded = CONFESSION.encode("utf-8")
    except UnicodeEncodeError:
        sys.exit("Invalid confession: must be valid UTF-8 text.")
    if not 1 <= len(CONFESSION) <= 200:
        sys.exit("Invalid confession: must contain 1 to 200 characters.")
    if not CONFESSION.strip():
        sys.exit("Invalid confession: must not contain only whitespace.")
    if CONFESSION != CONFESSION.strip():
        sys.exit("Invalid confession: must not have leading or trailing whitespace.")
    if CONFESSION[-1] not in ".!?" or any(
        char in ".!?" for char in CONFESSION[:-1]
    ):
        sys.exit("Invalid confession: must be one sentence with one terminal punctuation mark.")

    output_dir = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(encoded)


if __name__ == "__main__":
    main()
