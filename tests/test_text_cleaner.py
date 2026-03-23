from app.utils.text_cleaner import clean_text


def test_clean_text_removes_empty_lines() -> None:
    raw = "Hello\n\nWorld \n  \nPython"
    assert clean_text(raw) == "Hello\nWorld\nPython"
