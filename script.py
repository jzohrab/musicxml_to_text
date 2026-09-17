import sys
from pathlib import Path
from music21 import converter, harmony
import re

def get_root_from_chord_symbol(c):
    "Returns root or None."
    parts = c.split("/")
    if len(parts) == 1:
        return None
    chord = parts[0]
    root_and_alters = parts[1].split(" ")
    return root_and_alters[0]

def move_root_to_end(c):
    "Moves the root after the alterations."
    root = get_root_from_chord_symbol(c)
    if root is None:
        return c
    ret = c.replace(f"/{root}", "")
    ret = ret.replace("  ", " ") # space after root
    ret = f"{ret}/{root}"
    return ret

def clean_chord_symbol(c):
    "Replace verbose chord name with cleaner value."
    # print(c)
    # print(move_root_to_end(c))
    c = move_root_to_end(c)

    # Example raw symbol: Em7/B- alter b5
    # Both the root and alterations are optional, e.g. these are valid:
    # Dm - nothing added
    # Dm7/C - root only
    # Em7 alter b5 - alters only
    # E7/B add b9 - root and alters

    flat_symbol = "\u266d" # flat, not just plain 'b' character
    half_dim_symbol = "\u00f8"
    dim_symbol = "o"  # "\u00b0"
    major_7_symbol = "\u0394"

    ret = (
        c
        .replace("-", flat_symbol)
        .replace("m7 alter b5", f"{half_dim_symbol}")
        .replace("dim", dim_symbol)
        .replace("m7", "-7")
        .replace("m9", "-9")
        .replace("maj7", f"{major_7_symbol}7")
        .replace("maj9", f"{major_7_symbol}9")
        .replace("M9", f"{major_7_symbol}9")
        .replace("6 add 9", "6/9")
        .replace("sus add 7", "7sus")
        .replace("7 add b9", f"7{flat_symbol}9")
        .replace("7 add #9", "7#9")
        .replace("7 add #11", "7#11")
        .replace("7 add b13", f"7{flat_symbol}13")
    )

    ret = re.sub(r"m$", "-", ret)
    return ret


def chords_by_measure(xml_path: Path):
    score = converter.parse(xml_path)
    part = score.parts[0]

    measures_output = []
    for measure in part.getElementsByClass('Measure'):
        chords = [
            clean_chord_symbol(h.figure)
            for h in measure.getElementsByClass(harmony.ChordSymbol)
        ]
        measures_output.append(" ".join(chords))

    line = " | ".join(measures_output) + " |"
    print(line)


def main():
    if len(sys.argv) < 2:
        print("Usage: extract_chords.py <file.musicxml>")
        sys.exit(1)

    files = sys.argv[1:]
    for f in files:
        xml_path = Path(f)
        if not xml_path.exists():
            print(f"File not found: {xml_path}")
            sys.exit(1)
        print(f"\n{f}")
        chords_by_measure(xml_path)


if __name__ == "__main__":
    main()
