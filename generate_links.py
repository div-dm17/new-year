#!/usr/bin/env python3
"""Generate personalized New Year 2027 greeting links with random custom notes."""

from pathlib import Path
import random
import sys
from urllib.parse import urlencode

BASE_URL = "https://div-dm17.github.io/new-year/"
DEFAULT_FROM = "Divyanshu"
TARGET_YEAR = 2027

NOTES = [
    "May 2027 bring calm mornings, bold wins, and unforgettable memories.",
    "Wishing you good health, big breakthroughs, and peace all year long.",
    "Here is to new adventures, bright days, and goals turned into reality.",
    "May this year reward your hard work with joy, clarity, and success.",
    "Wishing you and your family warmth, laughter, and prosperity in 2027.",
    "Step into 2027 with courage—may every month bring something to smile about.",
    "Cheers to fresh beginnings, strong friendships, and golden moments ahead.",
    "May 2027 be your healthiest, happiest, and most fulfilling year yet.",
    "Sending you good vibes, steady focus, and endless reasons to celebrate.",
    "Hope 2027 surprises you with amazing opportunities and quiet happiness.",
    "Wishing you a year full of growth, travel, and moments worth keeping.",
    "May every dream you chase in 2027 find its way to you effortlessly.",
    "Here is to brighter mornings, fearless choices, and a brilliant 2027.",
    "Wishing you endless energy, peace of mind, and wins big and small.",
    "May 2027 bring you closer to everything you have been working toward.",
]


def build_link(to_name: str, from_name: str, note: str, year: int = TARGET_YEAR) -> str:
    params = {
        "to": to_name.strip(),
        "from": from_name.strip(),
        "msg": note.strip(),
        "card": "lunar",
        "year": str(year),
    }
    return f"{BASE_URL}?{urlencode(params)}"


def main() -> None:
    if len(sys.argv) > 1:
        names = [arg.strip() for arg in sys.argv[1:] if arg.strip()]
    else:
        names_file = Path(__file__).with_name("names.txt")
        if names_file.exists():
            names = [line.strip() for line in names_file.read_text(encoding="utf-8").splitlines() if line.strip()]
        else:
            print("Enter names separated by commas (or one per line, then press Enter twice):")
            lines = []
            while True:
                try:
                    line = input().strip()
                except EOFError:
                    break
                if not line:
                    break
                lines.extend([n.strip() for n in line.split(",") if n.strip()])
            names = lines

    if not names:
        print("No names provided. Pass names as arguments or put them in names.txt.")
        return

    from_name = DEFAULT_FROM
    pool = NOTES.copy()
    random.shuffle(pool)

    out_lines = []
    for idx, raw_name in enumerate(names):
        name = " ".join(w.capitalize() for w in raw_name.split())
        if not pool:
            pool = NOTES.copy()
            random.shuffle(pool)
        note = pool.pop()
        url = build_link(name, from_name, note)
        out_lines.append(f"{idx + 1}. {name}\n   Note: {note}\n   Link: {url}\n")

    output_text = "\n".join(out_lines)
    out_file = Path(__file__).with_name("shared_links.txt")
    out_file.write_text(output_text, encoding="utf-8")
    print(output_text)
    print(f"Saved {len(names)} personalized links to {out_file}")


if __name__ == "__main__":
    main()
