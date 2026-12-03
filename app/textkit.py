def count_words(text):
    return len(text.split())


def reverse_words(text):
    return " ".join(reversed(text.split()))


def clean_text(text):
    return " ".join(text.lower().split())


def capitalize_words(text):
    return text.title()


def shorten(text, max_words):
    words = text.split()

    if len(words) <= max_words:
        return text

    return " ".join(words[:max_words]) + " ..."