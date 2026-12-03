import importlib
from pathlib import Path
from app import config


def test_api_key_comes_from_env(monkeypatch):
    with monkeypatch.context() as m:
        m.setenv("API_KEY", "key-from-test")
        importlib.reload(config)
        assert config.API_KEY == "key-from-test"

    importlib.reload(config)


def test_max_words_comes_from_env_as_int(monkeypatch):
    with monkeypatch.context() as m:
        m.setenv("MAX_WORDS", "3")
        importlib.reload(config)
        assert config.MAX_WORDS == 3
        assert isinstance(config.MAX_WORDS, int)

    importlib.reload(config)


def test_no_secret_in_source():
    source = Path("app/config.py").read_text(
        encoding="utf-8"
    )
    assert "tk-demo-" not in source


def test_student_id_is_set():
    assert config.STUDENT_ID.isdigit()
    assert len(config.STUDENT_ID) == 11