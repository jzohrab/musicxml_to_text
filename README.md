# musicxml to text

Hacky script from chatgpt to convert musicxml to text, to create small portable text file charts.

## Sample run:

Using a musicxml file exported from iReal Pro:

```
$ python script.py ~/Downloads/*.musicxml

/Users/jeff/Downloads/How High The Moon.musicxml
GΔ7 | GΔ7 | G-7 | C7 | FΔ7 | FΔ7 | F-7 | B♭7 ... [etc, snipped ]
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