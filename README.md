# Shorthand Expander

A command-line tool that expands clinical abbreviations into plain English.
Built as a Python learning project by a physiotherapist learning software engineering.

It uses only a dictionary of abbreviations, with no patient data.

## Example

```
Write your note here: Pt c/o LBP, reports DOMS.
Expanded note: patient complains of low back pain, reports delayed onset muscle soreness.
```

## Features

- Expands known abbreviations while keeping punctuation
- Flags unknown all-caps abbreviations
- Add new abbreviations, with a check before overwriting
- Saves abbreviations to `abbreviations.json`

## How to run

Requires Python 3.9 or newer.

```
python3 app.py
```

Run the tests:

```
python3 test_shorthand_expander.py
```
## Versions

- **V1 (December 2026):** command-line app to expand notes, flag unknown abbreviations, and add abbreviations with an overwrite check

## What's next

- A Flask web version so colleagues can submit abbreviations
- Handling abbreviations with more than one meaning