def load_words(filename):
    with open(filename, "r", encoding="utf-8") as file:
        words = [line.strip() for line in file if line.strip()]

    return sorted(words)


def linear_search(words, prefix):
    results = []

    for word in words:
        if word.startswith(prefix):
            results.append(word)

    return results[:10]


def main():
    words = load_words("data/words_alpha.txt")

    print("Search Autocomplete System")
    print(f"Loaded {len(words)} words.")

    while True:
        prefix = input("\nEnter a prefix (or quit): ").strip().lower()

        if prefix == "quit":
            break

        if not prefix:
            continue

        results = linear_search(words, prefix)

        if results:
            print("Suggestions:")

            for word in results:
                print(word)
        else:
            print("No matching words found.")


if __name__ == "__main__":
    main()