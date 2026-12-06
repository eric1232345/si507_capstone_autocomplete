"""Trie data structure for English word searches."""


class TrieNode:
    """Represent a single node in a Trie.

    Invariants:
        Each child key represents one lowercase English letter.
        Each child value is another TrieNode.
        is_end is True only when the path represents
        a complete stored word.
    """

    def __init__(self):
        self.children = {}
        self.is_end = False


class Trie:
    """Store words in a prefix tree.

    Invariants:
        The root represents the empty prefix.
        Every complete stored word ends at a node
        whose is_end attribute is True.
        Duplicate insertions do not create duplicate words.

    Words and queries are expected to be normalized
    lowercase English letters.
    """

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        """Insert a non-empty normalized word into the Trie."""

        node = self.root

        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()

            node = node.children[char]

        node.is_end = True

    def find_node(self, prefix):
        """Return the node for a prefix, or None if absent."""

        node = self.root

        for char in prefix:
            if char not in node.children:
                return None

            node = node.children[char]

        return node

    def search(self, word):
        """Return True if the complete word exists."""

        node = self.find_node(word)

        return node is not None and node.is_end

    def autocomplete(self, prefix, limit=10):
        """Return up to limit matching words in alphabetical order."""

        if limit <= 0:
            return []

        node = self.find_node(prefix)

        if node is None:
            return []

        results = []

        self._collect_words(node, prefix, results, limit)

        return results

    def _collect_words(self, node, current_word, results, limit):
        """Collect matching words using depth-first search."""

        if len(results) >= limit:
            return

        if node.is_end:
            results.append(current_word)

        for char in sorted(node.children):
            if len(results) >= limit:
                break

            self._collect_words(
                node.children[char],
                current_word + char,
                results,
                limit
            )

    def count_prefix(self, prefix):
        """Count all complete words starting with the prefix."""

        node = self.find_node(prefix)

        if node is None:
            return 0

        return self._count_words(node)

    def _count_words(self, node):
        """Count complete words in a subtree."""

        count = 0

        if node.is_end:
            count += 1

        for child in node.children.values():
            count += self._count_words(child)

        return count


if __name__ == "__main__":
    trie = Trie()

    words = ["app", "apple", "apply", "bat", "cat"]

    for word in words:
        trie.insert(word)

    print("Prefix search:", trie.autocomplete("app"))
    print("Exact search:", trie.search("apple"))
    print("Prefix count:", trie.count_prefix("app"))
