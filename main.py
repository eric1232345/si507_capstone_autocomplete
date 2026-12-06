"""Command-line interface for the autocomplete system."""

from data_loader import load_words
from trie import Trie


def main():
    """Run the interactive word exploration program."""

    words = load_words()

    trie = Trie()

    for word in words:
        trie.insert(word)

    print("Search Autocomplete System")
    print(f"Loaded {len(words)} words.")
    print("Trie built successfully.")

    while True:
        print("\n===== Main Menu =====")
        print("1. Prefix Search")
        print("2. Exact Word Search")
        print("3. Prefix Statistics")
        print("4. Exit")

        choice = input("Select an option: ").strip()

        if choice == "4":
            print("Goodbye!")
            break

        if choice not in ["1", "2", "3"]:
            print("Invalid option.")
            continue

        query = input(
            "Enter a word or prefix: "
        ).strip().lower()

        if not query or not query.isascii() or not query.isalpha():
            print("Please enter English letters only.")
            continue

        if choice == "1":
            results = trie.autocomplete(query)

            if results:
                print("Suggestions:")

                for word in results:
                    print(word)

            else:
                print("No matching words found.")

        elif choice == "2":
            if trie.search(query):
                print("Word found in the dataset.")
            else:
                print("Word not found in the dataset.")

        elif choice == "3":
            count = trie.count_prefix(query)

            print(f"Matching words: {count}")


if __name__ == "__main__":
    main()
