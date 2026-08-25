"""Existing tests for reportgen - establishes the test-file convention the
Test Agent should follow when adding new tests (e.g. a bug-fix
reproduction test)."""
from reportgen import export, summarize


def test_summarize_basic():
    result = summarize([1, 2, 3])
    assert result == {"count": 3, "total": 6, "average": 2.0}


def test_export_csv():
    rows = [{"a": 1, "b": 2}]
    csv_text = export(rows)
    assert "a,b" in csv_text
    assert "1,2" in csv_text
