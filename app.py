"""Streamlit interface for the search autocomplete system."""

import pandas as pd
import streamlit as st

from data_loader import load_words
from benchmark import build_trie, RESULT_PATH


@st.cache_resource
def initialize_system():
    """Load the dataset and build the Trie once."""

    words = load_words()
    trie = build_trie(words)

    return words, trie


def get_query(label):
    """Read and validate a normalized user query."""

    query = st.text_input(label).strip().lower()

    if not query:
        st.info("Enter English letters to begin.")
        return None

    if not query.isascii() or not query.isalpha():
        st.warning("Please enter English letters only.")
        return None

    return query


def show_prefix_search(trie):
    """Display alphabetical autocomplete suggestions."""

    st.header("Prefix Search")

    st.write(
        "Enter a prefix to find up to 10 matching words."
    )

    query = get_query("Enter a prefix")

    if query is None:
        return

    results = trie.autocomplete(query)

    if results:
        st.subheader("Suggestions")

        for word in results:
            st.write("- " + word)
    else:
        st.info("No matching words found.")


def show_exact_search(trie):
    """Check whether a complete word exists."""

    st.header("Exact Word Search")

    st.write(
        "Check whether a complete word exists in the dataset."
    )

    query = get_query("Enter a complete word")

    if query is None:
        return

    if trie.search(query):
        st.success("Word found in the dataset.")
    else:
        st.warning("Word not found in the dataset.")


def show_prefix_statistics(words, trie):
    """Display the number and percentage of matching words."""

    st.header("Prefix Statistics")

    st.write(
        "Count all words that begin with a given prefix."
    )

    query = get_query("Enter a prefix")

    if query is None:
        return

    count = trie.count_prefix(query)

    percentage = (
        count / len(words) * 100
        if words else 0
    )

    col1, col2 = st.columns(2)

    col1.metric("Matching Words", f"{count:,}")

    col2.metric(
        "Percentage of Dataset",
        f"{percentage:.2f}%"
    )

    st.progress(count / len(words) if words else 0.0)

    st.caption(
        f"{count:,} out of {len(words):,} words "
        f"start with '{query}'."
    )


def show_benchmark():
    """Visualize previously measured benchmark results."""

    st.header("Algorithm Comparison")

    st.write(
        "Compare linear search and Trie using "
        "measured benchmark results."
    )

    if not RESULT_PATH.exists():
        st.warning(
            "Benchmark results are missing. "
            "Run python benchmark.py first."
        )
        return

    df = pd.read_csv(
        RESULT_PATH,
        dtype={"prefix": str}
    )

    prefixes = df["prefix"].unique().tolist()

    prefix = st.selectbox(
        "Select a prefix",
        prefixes
    )

    selected = df[
        df["prefix"] == prefix
    ].sort_values("dataset_size")

    latest = selected.iloc[-1]

    st.subheader("Performance on the Largest Dataset")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Linear Search (ms)",
        f"{latest['linear_ms']:.6f}"
    )

    col2.metric(
        "Trie Search (ms)",
        f"{latest['trie_ms']:.6f}"
    )

    col3.metric(
        "Speedup",
        f"{latest['speedup']:.2f}x"
    )

    # Chart 1: Search execution time
    st.subheader("1. Search Time vs. Dataset Size")

    timing = selected.set_index("dataset_size")[
        ["linear_ms", "trie_ms"]
    ]

    timing = timing.rename(columns={
        "linear_ms": "Linear Search",
        "trie_ms": "Trie"
    })

    st.line_chart(timing)

    st.caption(
        "Median execution time per query "
        "in milliseconds. Lower is better."
    )

    # Construction time and memory are repeated
    # for every prefix, so retain one row per size.
    costs = df.drop_duplicates(
        subset="dataset_size"
    ).sort_values("dataset_size")

    costs = costs.set_index("dataset_size")

    # Chart 2: Index construction time
    st.subheader("2. Additional Index Construction Time")

    build_time = costs[
        ["linear_build_ms", "trie_build_ms"]
    ].rename(columns={
        "linear_build_ms": "Linear Search",
        "trie_build_ms": "Trie"
    })

    st.bar_chart(build_time)

    st.caption(
        "Additional index construction time "
        "in milliseconds."
    )

    # Chart 3: Additional index memory
    st.subheader("3. Additional Index Memory")

    memory = costs[
        ["linear_index_mib", "trie_index_mib"]
    ].rename(columns={
        "linear_index_mib": "Linear Search",
        "trie_index_mib": "Trie"
    })

    st.bar_chart(memory)

    st.caption(
        "Additional retained Python allocations "
        "in MiB, excluding the original word list."
    )

    # Detailed benchmark results
    st.subheader("4. Detailed Results")

    table = selected[
        [
            "dataset_size",
            "prefix",
            "match_count",
            "linear_ms",
            "trie_ms",
            "speedup"
        ]
    ]

    st.dataframe(
        table.round(6),
        hide_index=True
    )

    if latest["speedup"] > 1:
        st.success(
            "Trie was faster for this prefix "
            "on the largest dataset."
        )
    elif latest["speedup"] < 1:
        st.info(
            "Linear search was faster for this prefix "
            "on the largest dataset."
        )
    else:
        st.info("Both algorithms had equal measured times.")

    st.caption(
        "Measurements depend on hardware and Python version. "
        "These are recorded benchmark results, "
        "not live performance measurements."
    )


def main():
    """Run the Streamlit application."""

    st.set_page_config(
        page_title="Search Autocomplete System",
        page_icon="🔍",
        layout="wide"
    )

    st.title("Search Autocomplete System")

    st.write(
        "Explore English words and compare "
        "linear search with Trie."
    )

    words, trie = initialize_system()

    st.sidebar.header("Navigation")

    mode = st.sidebar.radio(
        "Select a feature",
        [
            "Prefix Search",
            "Exact Word Search",
            "Prefix Statistics",
            "Algorithm Comparison"
        ]
    )

    st.sidebar.divider()

    st.sidebar.metric(
        "Dataset Size",
        f"{len(words):,}"
    )

    st.sidebar.markdown(
        "[English Words Dataset]"
        "(https://github.com/dwyl/english-words)"
    )

    if mode == "Prefix Search":
        show_prefix_search(trie)

    elif mode == "Exact Word Search":
        show_exact_search(trie)

    elif mode == "Prefix Statistics":
        show_prefix_statistics(words, trie)

    else:
        show_benchmark()


if __name__ == "__main__":
    main()