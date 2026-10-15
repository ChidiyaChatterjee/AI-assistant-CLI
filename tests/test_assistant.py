from app.assistant import Assistant
from unittest.mock import Mock
import requests

def test_respond_returns_gemini_text():
    assistant = Assistant("dummy_api_key", "dummy_model_name", "dummy_app_name")
    fake_response = Mock()

    fake_response.status_code = 200

    fake_response.json.return_value = {
        "candidates": [
            {
                "content": {
                    "parts": [
                        {"text": "Hello from Chibi!"}
                    ]
                }
            }
        ]
    }

    assistant.session.post = Mock(return_value=fake_response)

    assert assistant.respond("Hi!") == "Hello from Chibi!"
    fake_response.raise_for_status.assert_called_once_with()



def test_respond_handles_http_error():
    assistant = Assistant("dummy_api_key", "dummy_model_name", "dummy_app_name")   
    fake_response = Mock()

    fake_response.raise_for_status.side_effect = (
        requests.exceptions.HTTPError("401 Unauthorized")
    )
    assistant.session.post = Mock(return_value=fake_response)

    assert assistant.respond("Hi!") == "Sorry, Gemini is currently unavailable."
    fake_response.raise_for_status.assert_called_once_with()



def test_respond_handles_timeout():
    assistant = Assistant("dummy_api_key", "dummy_model_name", "dummy_app_name")

    assistant.session.post = Mock(
        side_effect=requests.exceptions.Timeout
    )

    result = assistant.respond("Hi!")

    assert result == "Sorry, Gemini takes too long to respond."

def test_history_is_updated_after_successful_response():
    assistant = Assistant("dummy_api_key", "dummy_model_name", "dummy_app_name")
    fake_response = Mock()

    fake_response.status_code = 200
    fake_response.json.return_value = {
        "candidates": [
            {
                "content": {
                    "parts": [
                        {"text": "Hello from Chibi!"}
                    ]
                }
            }
        ]
    }

    assistant.session.post = Mock(return_value=fake_response)

    user_message = "Hi!"
    assistant.respond(user_message)

    assert assistant.history == [
        {"role": "user", "parts": [{"text": user_message}]},
        {"role": "model", "parts": [{"text": "Hello from Chibi!"}]},
    ]



def test_history_is_not_updated_after_timeout():
    assistant = Assistant("dummy_api_key", "dummy_model_name", "dummy_app_name")

    assistant.session.post = Mock(
        side_effect=requests.exceptions.Timeout
    )

    assistant.respond("Hi!")

    assert assistant.history == []


def test_respond_handles_connection_error():
    assistant = Assistant("dummy_api_key", "dummy_model_name", "dummy_app_name")

    assistant.session.post = Mock(
        side_effect=requests.exceptions.ConnectionError
    )

    assert assistant.respond("Hi!") == "Sorry, Connection reset, network unavailable."


def test_respond_handles_request_exception():
    assistant = Assistant("dummy_api_key", "dummy_model_name", "dummy_app_name")

    assistant.session.post = Mock(
        side_effect=requests.exceptions.RequestException
    )

    assert assistant.respond("Hi!") == "Sorry, Gemini is currently unavailable."


def test_respond_handles_empty_candidates():
    assistant = Assistant("dummy_api_key", "dummy_model_name", "dummy_app_name")
    fake_response = Mock()

    fake_response.status_code = 200
    fake_response.json.return_value = {"candidates": []}

    assistant.session.post = Mock(return_value=fake_response)

    assert assistant.respond("Hi!") == "No response received."

def test_respond_handles_invalid_json():
    assistant = Assistant("dummy_api_key", "dummy_model_name", "dummy_app_name")
    fake_response = Mock()

    fake_response.status_code = 200
    fake_response.json.side_effect = ValueError("Invalid JSON")

    assistant.session.post = Mock(return_value=fake_response)

    assert assistant.respond("Hi!") == "No response received."