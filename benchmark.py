"""Compare linear search and Trie performance."""

import argparse
import csv
import gc
import random
import time
import timeit
import tracemalloc

from pathlib import Path
from statistics import median

from data_loader import load_words
from linear_search import linear_search
from trie import Trie


SEED = 42
SIZES = [1000, 10000, 100000]

REPEATS = 5
QUERIES_PER_REPEAT = 30

RESULT_PATH = (
    Path(__file__).resolve().parent
    / "results"
    / "benchmark_results.csv"
)


def build_trie(words):
    """Build a Trie containing the given words."""

    trie = Trie()

    for word in words:
        trie.insert(word)

    return trie


def measure_search(function):
    """Return median execution time per query in milliseconds."""

    times = timeit.repeat(
        function,
        repeat=REPEATS,
        number=QUERIES_PER_REPEAT
    )

    return median(times) / QUERIES_PER_REPEAT * 1000


def measure_trie_memory(words):
    """Measure additional retained Trie memory in MiB."""

    gc.collect()

    tracemalloc.start()

    try:
        trie = build_trie(words)

        current, peak = tracemalloc.get_traced_memory()

    finally:
        tracemalloc.stop()

    del trie

    return current / (1024 ** 2)


def benchmark_dataset(words, prefixes):
    """Benchmark both algorithms on the same word list."""

    print(f"\nDataset size: {len(words):,}")

    gc.collect()

    start = time.perf_counter()

    trie = build_trie(words)

    build_ms = (time.perf_counter() - start) * 1000

    rows = []

    for prefix in prefixes:

        # Independent reference result
        matches = [
            word for word in words
            if word.startswith(prefix)
        ]

        expected = matches[:10]

        # Verify correctness before measuring performance
        linear_result = linear_search(words, prefix)
        trie_result = trie.autocomplete(prefix)

        if linear_result != expected or trie_result != expected:
            raise AssertionError(
                f"Incorrect search result for prefix: {prefix}"
            )

        # Measure search time
        linear_ms = measure_search(
            lambda: linear_search(words, prefix)
        )

        trie_ms = measure_search(
            lambda: trie.autocomplete(prefix)
        )

        speedup = linear_ms / trie_ms

        rows.append({
            "dataset_size": len(words),
            "prefix": prefix,
            "match_count": len(matches),
            "linear_ms": linear_ms,
            "trie_ms": trie_ms,
            "speedup": speedup
        })

        print(
            f"Prefix: {prefix:<12} "
            f"Linear: {linear_ms:>10.6f} ms  "
            f"Trie: {trie_ms:>10.6f} ms  "
            f"Speedup: {speedup:>10.2f}x"
        )

    # Release the first Trie before measuring memory
    del trie

    gc.collect()

    # Measure memory separately from execution time
    memory_mib = measure_trie_memory(words)

    for row in rows:
        row["linear_build_ms"] = 0.0
        row["trie_build_ms"] = build_ms
        row["linear_index_mib"] = 0.0
        row["trie_index_mib"] = memory_mib

    print(f"Trie build time: {build_ms:.2f} ms")
    print(f"Additional Trie memory: {memory_mib:.2f} MiB")

    return rows


def save_results(rows, filename):
    """Save benchmark measurements to a CSV file."""

    filename.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(
        filename, "w", newline="", encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=list(rows[0].keys())
        )

        writer.writeheader()
        writer.writerows(rows)

    print(f"\nResults saved to: {filename}")


def main():
    """Run the benchmark on multiple dataset sizes."""

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--quick",
        action="store_true",
        help="Run a small benchmark for debugging"
    )

    args = parser.parse_args()

    words = load_words()

    if not words:
        raise ValueError("The dataset is empty.")

    print("Search Autocomplete Benchmark")
    print(f"Total words: {len(words):,}")

    # Create a reproducible randomized ordering
    rng = random.Random(SEED)

    shuffled_words = rng.sample(words, len(words))

    # Select a prefix that is absent from the full dataset
    missing_prefix = "zzzzzzzz"

    while any(
        word.startswith(missing_prefix)
        for word in words
    ):
        missing_prefix += "z"

    prefixes = [
        "a",
        "app",
        "computer",
        "z",
        missing_prefix
    ]

    # Select dataset sizes
    if args.quick:
        sizes = [min(1000, len(words))]
    else:
        sizes = sorted(set(
            [size for size in SIZES if size < len(words)]
            + [len(words)]
        ))

    all_results = []

    for size in sizes:

        # Both algorithms receive the same sorted subset
        subset = sorted(shuffled_words[:size])

        rows = benchmark_dataset(subset, prefixes)

        all_results.extend(rows)

    if args.quick:
        print("\nQuick benchmark completed.")
        print("No final CSV file was written.")
    else:
        save_results(all_results, RESULT_PATH)


if __name__ == "__main__":
    main()