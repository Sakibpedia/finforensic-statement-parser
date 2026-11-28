from finforensic_statement_parser.statement import analyze, parse_date

def test_date_formats():
    assert parse_date("01/02/2026") == "2026-02-01"
    assert parse_date("2026-02-01") == "2026-02-01"

def test_direction():
    rows = [{"date": "2026-01-01", "amount": "-25"}]
    assert analyze(rows)["rows"][0]["direction"] == "debit"
