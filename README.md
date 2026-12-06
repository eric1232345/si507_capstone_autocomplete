# Search Autocomplete System

SI 507 Fall 2026 Capstone Project

## Project Overview

This project is an English word autocomplete system that
compares linear search and Trie in terms of search
performance, construction time, and memory usage.

The system uses a dataset of 370,105 unique English words
and provides both a Streamlit web interface and a
command-line interface.

## Features

- Prefix Search: Return up to 10 matching words in
  alphabetical order.
- Exact Word Search: Check whether a word exists.
- Prefix Statistics: Count all words matching a prefix.
- Algorithm Comparison: Visualize measured performance
  differences between linear search and Trie.

## Installation

Clone the repository:

```bash
git clone https://github.com/eric1232345/si507_capstone_autocomplete.git
cd si507_capstone_autocomplete
```

Install the required Python packages:

```bash
python -m pip install -r requirements.txt
```

## Dataset

The project uses the English Words dataset:

https://github.com/dwyl/english-words

The dataset is included in the repository:

data/words_alpha.txt

No additional data download is required.

The data-loading module removes invalid entries,
normalizes words to lowercase, removes duplicates,
and sorts the words alphabetically.

To verify data loading:

```bash
python data_loader.py
```

## Run the Web Application

```bash
python -m streamlit run app.py
```

Open the local application in a browser:

http://localhost:8501

Use the sidebar to navigate between the four features.

## Run the Command-Line Interface

```bash
python main.py
```

The command-line interface supports prefix search,
exact word search, and prefix statistics.

## Run the Tests

```bash
python -m pytest -v
```

The test suite verifies:

- Exact word search.
- Alphabetical ordering.
- Result limits.
- Duplicate insertion.
- Nonexistent prefixes.
- Agreement with an independent reference result.
- Data cleaning and loading.

## Run the Benchmark

For a small benchmark:

```bash
python benchmark.py --quick
```

For the complete benchmark:

```bash
python benchmark.py
```

The complete benchmark saves its results to:

results/benchmark_results.csv

Previously measured results are included in the
repository, so rerunning the benchmark is optional.

## Benchmark Summary

The full dataset contains 370,105 words.

For the prefix "z":

| Algorithm | Search Time |
| --- | ---: |
| Linear Search | 20.360877 ms |
| Trie | 0.008517 ms |

Trie achieved approximately 2,391x speedup for this
query in the recorded benchmark.

However, linear search was faster for the prefix "a",
because it could find ten matching words near the
beginning of the sorted list.

Trie construction required approximately 1.06 seconds
and 227.74 MiB of additional retained Python allocations
for the full dataset.

These measurements depend on the execution environment.

## Project Structure

```text
si507_capstone_autocomplete/
├── data/
│   └── words_alpha.txt
├── results/
│   └── benchmark_results.csv
├── tests/
│   ├── test_search.py
│   └── test_data_loader.py
├── app.py
├── main.py
├── trie.py
├── linear_search.py
├── data_loader.py
├── benchmark.py
├── requirements.txt
├── pytest.ini
├── SPEC.md
├── AI_LOG.md
├── README.md
└── .gitignore
```

## Limitations

- Suggestions are ranked alphabetically rather than
  by word frequency or relevance.
- The dataset does not contain word definitions.
- Trie requires additional construction time and memory.
- Trie is not guaranteed to outperform linear search
  for every query.
- Benchmark results represent selected prefix queries,
  not every possible workload.

## Documentation

- SPEC.md: System specification and algorithm contracts.
- AI_LOG.md: Documentation of AI-assisted development.
- tests/: Correctness evaluation using pytest.
