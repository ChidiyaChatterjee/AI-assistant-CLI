from app import main as main_module


def test_main_exits_when_user_enters_exit(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", lambda prompt: "exit")

    main_module.main()

    captured = capsys.readouterr()
    assert "Chibi: Goodbye!" in captured.out

def test_main_ignores_empty_input(monkeypatch, capsys):
    from unittest.mock import Mock, patch

    inputs = iter(["", "exit"])
    monkeypatch.setattr("builtins.input", lambda prompt: next(inputs))

    with patch("app.main.Assistant") as mock_assistant:
        main_module.main()

        mock_assistant.assert_called_once()
        mock_assistant.return_value.respond.assert_not_called()

    captured = capsys.readouterr()
    assert "Chibi: Goodbye!" in captured.out

def test_main_displays_assistant_response(monkeypatch, capsys):
    from unittest.mock import patch

    inputs = iter(["Hi Chibi!", "exit"])
    monkeypatch.setattr("builtins.input", lambda prompt: next(inputs))

    with patch("app.main.Assistant") as mock_assistant:
        mock_assistant.return_value.respond.return_value = "Hello! How can I help?"

        main_module.main()

        mock_assistant.return_value.respond.assert_called_once_with("Hi Chibi!")

    captured = capsys.readouterr()
    assert "Chibi: Hello! How can I help?" in captured.out
    assert "Chibi: Goodbye!" in captured.out

def test_entry_point(monkeypatch, capsys):
    import runpy
    import sys
    from unittest.mock import patch

    monkeypatch.setattr("builtins.input", lambda prompt: "exit")

    with patch("app.assistant.Assistant") as mock_assistant:
        sys.modules.pop("app.main", None)
        runpy.run_module("app.main", run_name="__main__")
        mock_assistant.assert_called_once()

    captured = capsys.readouterr()
    assert "Chibi: Goodbye!" in captured.out