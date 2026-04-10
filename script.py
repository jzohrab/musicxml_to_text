import sys
from pathlib import Path
from music21 import converter, harmony


def chords_by_measure(xml_path: Path):
    score = converter.parse(xml_path)
    part = score.parts[0]

    measures_output = []

    flat_symbol = "\u266d" # flat, not just plain 'b' character

    for measure in part.getElementsByClass('Measure'):
        chords = [
            h.figure
            for h in measure.getElementsByClass(harmony.ChordSymbol)
        ]
        chords = [
            (
                c
                .replace("m7 alter b5", f"m7{flat_symbol}5")
                .replace("7 add b9", f"7{flat_symbol}9")
                .replace("7 add #9", "7#9")
                .replace("7 add #11", "7#11")
                .replace("7 add b13", f"7{flat_symbol}13")
                .replace("-", flat_symbol)
            )
            for c in chords
        ]
        measures_output.append(" ".join(chords))

    line = " | ".join(measures_output) + " |"
    print(line)


def main():
    if len(sys.argv) < 2:
        print("Usage: extract_chords.py <file.musicxml>")
        sys.exit(1)

    xml_path = Path(sys.argv[1])

    if not xml_path.exists():
        print(f"File not found: {xml_path}")
        sys.exit(1)

    chords_by_measure(xml_path)


if __name__ == "__main__":
    main()
