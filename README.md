# musicxml to text

Hacky script from chatgpt to convert musicxml to text, to create small portable text file charts.

## Sample run:

Using a musicxml file exported from iReal Pro:

```
$ python script.py ~/Downloads/*.musicxml

/Users/jeff/Downloads/St. Thomas.musicxml
Cmaj7 F7 | Em7 A7 | Dm7 G7 | C6 | Cmaj7 F7 | ... [etc, snipped ]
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
python script.py ~/Downloads/*.musicxml 
```