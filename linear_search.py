"""Linear search algorithms for English word exploration."""


def linear_search(words, prefix, limit=10):
    """Return up to limit matching words from a sorted word list."""

    if limit <= 0:
        return []

    results = []

    for word in words:
        if word.startswith(prefix):
            results.append(word)

            if len(results) >= limit:
                break

    return results


def exact_search(words, target):
    """Return True if the target word exists in the word list."""

    for word in words:
        if word == target:
            return True

    return False


def count_prefix(words, prefix):
    """Count all words that start with the given prefix."""

    count = 0

    for word in words:
        if word.startswith(prefix):
            count += 1

    return count


if __name__ == "__main__":
    words = ["app", "apple", "application", "apply", "banana"]

    print("Prefix search:", linear_search(words, "app"))
    print("Exact search:", exact_search(words, "apple"))
    print("Prefix count:", count_prefix(words, "app"))
