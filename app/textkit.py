def count_words(text):
    return len(text.split())


def shorten(text, max_words):
    words = text.split()

    if len(words) <= max_words:
        return text

    return " ".join(words[:max_words]) + " ..."