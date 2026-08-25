"""reportgen: a tiny CLI tool for summarizing and exporting numeric reports."""
from __future__ import annotations

import argparse
import csv
import io


def summarize(items: list[float]) -> dict:
    """Summarize a list of numeric items: count, total, average."""
    total = sum(items)
    count = len(items)
    average = total / count
    return {"count": count, "total": total, "average": average}


def export(rows: list[dict], fmt: str = "csv") -> str:
    """Export a list of dict rows to the given format ('csv' only for now)."""
    if fmt != "csv":
        raise ValueError(f"unsupported format: {fmt}")
    if not rows:
        return ""
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=list(rows[0].keys()))
    writer.writeheader()
    writer.writerows(rows)
    return buf.getvalue()


def check_status(url: str) -> int:
    """Fetch a URL and return its HTTP status code."""
    import requests

    response = requests.get(url, timeout=5)
    return response.status_code


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="reportgen")
    parser.add_argument("numbers", nargs="*", type=float, help="numbers to summarize")
    parser.add_argument("--export", action="store_true", help="also export a sample report as CSV")
    args = parser.parse_args(argv)

    result = summarize(args.numbers)
    print(f"count={result['count']} total={result['total']} average={result['average']}")

    if args.export:
        rows = [{"n": n} for n in args.numbers]
        print(export(rows))


if __name__ == "__main__":
    main()
