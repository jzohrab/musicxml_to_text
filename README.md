# musicxml to text

Hacky script from chatgpt to convert musicxml to text, to create small portable text file charts.

## Sample run:

Using a musicxml file exported from iReal Pro:

```
$ python script.py ~/Downloads/my_foolish_heart.musicxml 
Gmaj7 Cmaj7 | Bm7 E7 | Am7 | C#m7 F#7♭9 | ... [etc, snipped ]
```

## Install

```
python3 -m venv .venv
source .venv/bin/activate
```

deps:

```
pip install music21
```

## Usage:

Save a musicxml file somewhere, then run the script:

```
python script.py ~/Downloads/someday.musicxml 
```