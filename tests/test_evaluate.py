import pytest
from unittest.mock import patch, MagicMock
import evaluate_tickets

def test_evaluate_reply_mocked():
    # Mock the OpenAI client response
    mock_response = MagicMock()
    mock_response.choices[0].message.content = "5|Good content|4|Well formatted"
    
    with patch.object(evaluate_tickets.client.chat.completions, "create", return_value=mock_response):
        result = evaluate_tickets.evaluate_reply("ticket text", "reply text")
        assert result == {
            "content_score": 5,
            "content_explanation": "Good content",
            "format_score": 4,
            "format_explanation": "Well formatted"
        }
