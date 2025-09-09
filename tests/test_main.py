# tests/test_main.py
import os
import pandas as pd
import pytest
from unittest.mock import patch
import evaluate_tickets

@pytest.fixture
def sample_csv(tmp_path):
    csv_content = "ticket,reply\nTicket 1,Reply 1\nTicket 2,Reply 2\n"
    csv_file = tmp_path / "tickets.csv"
    csv_file.write_text(csv_content)
    return csv_file

def test_main_creates_output_csv(tmp_path, sample_csv):
    # Patch evaluate_reply to return fixed results
    with patch("evaluate_tickets.evaluate_reply", return_value={
        "content_score": 5,
        "content_explanation": "Good content",
        "format_score": 4,
        "format_explanation": "Well formatted"
    }):
        cwd = os.getcwd()
        os.chdir(tmp_path)
        try:
            evaluate_tickets.main()
            out_file = tmp_path / "tickets_evaluated.csv"
            assert out_file.exists()
            
            # Check content of output CSV
            df_out = pd.read_csv(out_file)
            assert "ticket" in df_out.columns
            assert "reply" in df_out.columns
            assert "content_score" in df_out.columns
            assert df_out.shape[0] == 2
        finally:
            os.chdir(cwd)
