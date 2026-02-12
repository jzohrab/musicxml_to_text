from music21 import converter, harmony

def chords_by_measure(xml_path):
    score = converter.parse(xml_path)

    # Use the first part (where chord symbols usually live)
    part = score.parts[0]

    measures_output = []

    for measure in part.getElementsByClass('Measure'):
        chords = [
            h.figure
            for h in measure.getElementsByClass(harmony.ChordSymbol)
        ]

        # Even if no chords, keep empty measure for correct bar count
        measures_output.append(" ".join(chords))

    line = " | ".join(measures_output) + " |"

    print(line)


chords_by_measure("sample.musicxml")
