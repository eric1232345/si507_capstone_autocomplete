"""Test the correctness of Trie and linear search."""

import pytest

from trie import Trie
from linear_search import linear_search, exact_search, count_prefix


WORDS = [
    "apply",
    "cat",
    "apple",
    "app",
    "application",
    "bat"
]


@pytest.fixture
def trie():
    """Create a Trie containing a small test dataset."""

    tree = Trie()

    for word in WORDS:
        tree.insert(word)

    return tree


def test_exact_search(trie):
    """Test existing and nonexistent words."""

    assert trie.search("apple") is True
    assert trie.search("dog") is False


def test_prefix_is_not_word():
    """An existing prefix is not necessarily a stored word."""

    tree = Trie()
    tree.insert("apple")

    assert tree.search("app") is False
    assert tree.autocomplete("app") == ["apple"]


def test_autocomplete_order(trie):
    """Suggestions must be returned in alphabetical order."""

    assert trie.autocomplete("app") == [
        "app",
        "apple",
        "application",
        "apply"
    ]


def test_no_match(trie):
    """A nonexistent prefix must return no matches."""

    assert trie.autocomplete("zzz") == []
    assert trie.count_prefix("zzz") == 0


def test_duplicate_insertion(trie):
    """Inserting a duplicate must not increase the word count."""

    trie.insert("apple")

    assert trie.autocomplete("apple") == ["apple"]
    assert trie.count_prefix("app") == 4


def test_result_limit_and_full_count():
    """Suggestions are limited but prefix counts are not."""

    words = [
        "a" + char for char in "lkjihgfedcba"
    ]

    tree = Trie()

    for word in words:
        tree.insert(word)

    assert tree.autocomplete("a") == [
        "aa", "ab", "ac", "ad", "ae",
        "af", "ag", "ah", "ai", "aj"
    ]

    assert tree.count_prefix("a") == 12
    assert tree.autocomplete("a", limit=0) == []


@pytest.mark.parametrize(
    "prefix",
    ["app", "appl", "b", "cat", "zzz"]
)
def test_trie_matches_reference(trie, prefix):
    """Compare both algorithms with an independent reference."""

    expected = sorted(
        word for word in WORDS
        if word.startswith(prefix)
    )

    assert trie.autocomplete(prefix) == expected[:10]

    assert linear_search(
        sorted(WORDS), prefix
    ) == expected[:10]

    assert trie.count_prefix(prefix) == len(expected)

    assert count_prefix(
        sorted(WORDS), prefix
    ) == len(expected)

    assert trie.search(prefix) == (prefix in WORDS)

    assert exact_search(
        sorted(WORDS), prefix
    ) == (prefix in WORDS)
