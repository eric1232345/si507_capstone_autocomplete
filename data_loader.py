"""Load and clean the English word dataset."""

from pathlib import Path


DATA_PATH = Path(__file__).resolve().parent / "data" / "words_alpha.txt"


def load_words(filename=DATA_PATH):
    """Load unique lowercase English words in alphabetical order."""

    words = set()

    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            word = line.strip().lower()

            if word and word.isascii() and word.isalpha():
                words.add(word)

    return sorted(words)


if __name__ == "__main__":
    words = load_words()

    print(f"Loaded {len(words)} words.")
    print("First 10 words:")
    print(words[:10])
