"""Test the data cleaning and loading contract."""

from data_loader import load_words


def test_load_words(tmp_path):
    """Test cleaning, normalization, deduplication and sorting."""

    file = tmp_path / "words.txt"

    file.write_text(
        " Banana \n"
        "Apple\n"
        "apple\n"
        "\n"
        "cat123\n"
        "café\n"
        "cat\n",
        encoding="utf-8"
    )

    assert load_words(file) == [
        "apple",
        "banana",
        "cat"
    ]


def test_empty_file(tmp_path):
    """An empty file should produce an empty list."""

    file = tmp_path / "empty.txt"

    file.write_text("", encoding="utf-8")

    assert load_words(file) == []
