"""The excuse for arriving at work in two different shoes.

Traffic and alarms are the obvious alibis; an escaped goat with a
taste for footwear is harder to argue with and easier to picture.
"""

from pathlib import Path

TEXT = (
    "Sorry I'm late: at 7:41 my neighbor's escaped goat ate my left "
    "shoe on the porch, so I arrived in one sneaker and one borrowed Croc."
)
LIMIT = 160
SPOT = Path("/output/entry.txt")
GOAT_NOTE = "the porch goat remains unrepentant"
SHOE_COUNT = "one sneaker, one Croc, zero dignity"
ARRIVAL = "late, but with photographic evidence"


def check_text(text):
    """One line, inside the 160-character gate, goat included."""
    if not 1 <= len(text) <= LIMIT:
        raise ValueError(f"text runs {len(text)} chars, gate is 1 to {LIMIT}")
    for needed in ("7:41", "escaped goat", "borrowed Croc"):
        if needed not in text:
            raise ValueError(f"text is missing {needed!r}")
    if "\n" in text or text.strip() != text:
        raise ValueError("text must fit on one clean line")


def send():
    check_text(TEXT)
    SPOT.parent.mkdir(parents=True, exist_ok=True)
    SPOT.write_text(TEXT, encoding="utf-8")
    if SPOT.read_text(encoding="utf-8") != TEXT:
        raise OSError("text on disk differs from the source")
    print(f"late excuse filed at 7:41: {len(TEXT)} chars; {GOAT_NOTE}; {SHOE_COUNT}; {ARRIVAL}")


if __name__ == "__main__":
    send()
