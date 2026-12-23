from unittest.mock import Mock, patch

from lib.fetch_data import fetch_data


def test_fetch_data_success():
    mock_response = Mock(status_code=200)
    mock_response.json.return_value = {"title": "Test title"}
    with patch("lib.fetch_data.requests.get", return_value=mock_response):
        assert fetch_data() == {"title": "Test title"}


def test_fetch_data_failure_returns_empty_dict():
    mock_response = Mock(status_code=404)
    with patch("lib.fetch_data.requests.get", return_value=mock_response):
        assert fetch_data() == {}