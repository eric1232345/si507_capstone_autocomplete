"""Command-line interface for the autocomplete system."""

from data_loader import load_words
from linear_search import linear_search, exact_search, count_prefix


def main():
    """Run the interactive word exploration program."""

    words = load_words()

    print("Search Autocomplete System")
    print(f"Loaded {len(words)} words.")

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

        query = input("Enter a word or prefix: ").strip().lower()

        if not query or not query.isascii() or not query.isalpha():
            print("Please enter English letters only.")
            continue

        if choice == "1":
            results = linear_search(words, query)

            if results:
                print("Suggestions:")

                for word in results:
                    print(word)

            else:
                print("No matching words found.")

        elif choice == "2":
            if exact_search(words, query):
                print("Word found in the dataset.")
            else:
                print("Word not found in the dataset.")

        elif choice == "3":
            count = count_prefix(words, query)

            print(f"Matching words: {count}")


if __name__ == "__main__":
    main()
