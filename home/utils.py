BAD_WORDS = ["spam", "xxx"]

def check_bad_words(text):
    return any(word in text.lower() for word in BAD_WORDS)