import importlib
import sys
import pytest

def test_config_raises_when_api_key_missing(monkeypatch):
    monkeypatch.delenv("API_KEY", raising=False)
    monkeypatch.setattr("dotenv.load_dotenv", lambda: None)
    sys.modules.pop("app.config", None)

    with pytest.raises(ValueError, match="API_KEY is not set"):
        importlib.import_module("app.config")

def test_config_uses_default_model(monkeypatch):
    monkeypatch.setenv("API_KEY", "dummy-key")
    monkeypatch.delenv("MODEL_NAME", raising=False)
    monkeypatch.setattr("dotenv.load_dotenv", lambda: None)

    sys.modules.pop("app.config", None)
    config = importlib.import_module("app.config")

    assert config.MODEL_NAME == "gemini-3.6-flash"


def test_config_uses_environment_model(monkeypatch):
    monkeypatch.setenv("API_KEY", "dummy-key")
    monkeypatch.setenv("MODEL_NAME", "test-model")
    monkeypatch.setattr("dotenv.load_dotenv", lambda: None)

    sys.modules.pop("app.config", None)
    config = importlib.import_module("app.config")

    assert config.MODEL_NAME == "test-model"