"""Desktop GUI launcher for Bank Statement Parser."""

from finforensic_core.gui import launch
from finforensic_statement_parser.statement import analyze

if __name__ == "__main__":
    launch("Bank Statement Parser", analyze, db_path="finforensic-statement-parser-cases.db")
