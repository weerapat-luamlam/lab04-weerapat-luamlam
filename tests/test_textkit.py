from app.textkit import count_words, shorten


def test_count_words():
    assert count_words("hello first year") == 3


def test_count_words_empty():
    assert count_words("") == 0


def test_count_words_extra_spaces():
    assert count_words("hello   world") == 2


def test_count_words_single():
    assert count_words("hello") == 1


def test_shorten_long_text():
    assert shorten("hello first year", 2) == "hello first ..."


def test_shorten_empty():
    assert shorten("", 5) == ""


def test_shorten_keeps_short_text():
    assert shorten("hello world", 5) == "hello world"