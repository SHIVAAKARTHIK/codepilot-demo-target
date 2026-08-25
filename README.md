# reportgen

A tiny CLI tool for summarizing and exporting numeric reports. Used as the
demo target repo for [CodePilot](https://github.com/SHIVAAKARTHIK/codepilot-agent),
a multi-agent coding platform built for an AI Engineering Bootcamp capstone.

## Usage

```bash
python reportgen.py 1 2 3 4 5
```

Prints the count, total, and average of the given numbers.

```
python reportgen.py 1 2 3 4 5 --export
```

Prints the count, total, and average of the given numbers. If `--export` is included, exports the numbers to CSV format.

## Development

```bash
pip install -r requirements.txt
pytest
```
