import sys
from pathlib import Path
from music21 import converter, harmony


def chords_by_measure(xml_path: Path):
    score = converter.parse(xml_path)
    part = score.parts[0]

    measures_output = []

    for measure in part.getElementsByClass('Measure'):
        chords = [
            h.figure
            for h in measure.getElementsByClass(harmony.ChordSymbol)
        ]
        chords = [
            (
                c
                .replace("m7 alter b5", "m7b5")
                .replace("-", "\u266d")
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
