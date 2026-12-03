from app.config import APP_NAME, API_KEY, MAX_WORDS, STUDENT_ID
from app.textkit import count_words, shorten


def main():
    text = "hello first year students of Ubon University"

    print(f"{APP_NAME} for student {STUDENT_ID}")
    print(f"api key: {'set' if API_KEY else 'not set'}")
    print(f"count_words: {count_words(text)}")
    print(f"shorten({MAX_WORDS}): {shorten(text, MAX_WORDS)}")


if __name__ == "__main__":
    main()