# tests/test_errors.py
import os
import pytest
import evaluate_tickets

def test_main_missing_csv(tmp_path, capsys):
    os.chdir(tmp_path)
    evaluate_tickets.main()
    captured = capsys.readouterr()
    assert "tickets.csv not found" in captured.out

def test_main_missing_columns(tmp_path, capsys):
    csv_file = tmp_path / "tickets.csv"
    csv_file.write_text("wrong1,wrong2\nval1,val2\n")
    os.chdir(tmp_path)
    evaluate_tickets.main()
    captured = capsys.readouterr()
    assert "must contain 'ticket' and 'reply'" in captured.out
