# Search Autocomplete System - Specification

## 1. System Claims

This project is an English word autocomplete system that
allows users to explore a large English word dataset.

The system will provide four interaction modes:

1. Prefix Search: Return up to 10 words that start with
   the given prefix, in alphabetical order.
2. Exact Word Search: Check whether a complete word
   exists in the dataset.
3. Prefix Statistics: Count all words that start with
   a given prefix.
4. Algorithm Comparison: Compare the performance of
   linear search and Trie across different dataset sizes.

The interface will remove leading and trailing whitespace
and convert user input to lowercase. Empty inputs and
inputs containing non-English letters will be rejected.

If no matching words exist, prefix search returns an
empty list, exact word search returns False, and prefix
statistics returns zero.

The system currently has a basic command-line interface.
A Streamlit interface is planned for the final version.

## 2. Data Contract

### Data Source

- Dataset: English Words
- Source: https://github.com/dwyl/english-words
- File: words_alpha.txt
- Local path: data/words_alpha.txt

### Data Format

The dataset is a text file containing one English word
per line.

### Data Cleaning

The system will:

- Remove leading and trailing whitespace.
- Convert all words to lowercase.
- Remove empty lines.
- Remove entries containing characters outside a-z.
- Remove duplicate words.
- Sort words alphabetically.

### Data Assumptions

The source file is readable as UTF-8 text.
Each valid line represents one word.

The dataset contains a large collection of English words,
but it is not guaranteed to contain every English word.
It does not provide word frequency or definitions.

## 3. Data Structure and Algorithm Decision

### Chosen Data Structure: Trie

A Trie stores words as paths of characters.
Each node contains a dictionary of child nodes and
a flag indicating whether it marks the end of a word.

Words with common prefixes share the same path.

### Alternative: Linear Search

Linear search checks words in a sorted list using
the startswith() method. It stops after finding
the requested number of suggestions or reaching
the end of the list.

### Justification

A Trie can locate a prefix without scanning unrelated
words. It is expected to be useful for repeated prefix
queries on a large dataset, especially for rare or
nonexistent prefixes.

Linear search is simpler and requires no additional
search index, while Trie requires additional construction
time and memory.

### Time Complexity

Let N be the number of words, L the maximum word
length, P the prefix length, and V the number of
Trie nodes visited while collecting results.

| Operation | Linear Search | Trie |
| --- | --- | --- |
| Build additional index | None | O(NL) |
| Exact word search | O(NL) | O(L) |
| Prefix suggestions | O(NP) worst case | O(P + V) traversal |
| Prefix count | O(NP) | O(P + V) traversal |

These bounds assume dictionary lookups take constant
time on average. Trie traversal may also require
time to construct result strings and order child nodes.

The initial data loading and sorting costs are shared
by both approaches.

### Evaluation Plan

The two approaches will be evaluated using dataset
sizes of 1,000, 10,000, 100,000, and the full dataset.

The experiment will compare:

- Search execution time.
- Additional index construction time.
- Memory usage.

Both approaches will use identical datasets, queries,
and result limits.

### Benchmark Methodology

The benchmark uses four dataset sizes: 1,000,
10,000, 100,000, and the full dataset.

Random seed 42 is used to generate reproducible,
nested subsets of the original dataset. Each subset
is sorted before being passed to either algorithm.

Five prefixes are evaluated, including short,
long, alphabetically early, alphabetically late,
and nonexistent prefixes.

Both algorithms return up to ten suggestions
in alphabetical order. Their results are checked
against an independent reference before timing.

Search time is measured using timeit. Each timing
trial consists of 30 queries, and five trials are
performed for each condition. The median time
per query is reported in milliseconds.

Trie construction time is measured separately
using time.perf_counter().

Additional retained index memory is measured
using tracemalloc in a separate construction run.
The original word list is shared by both approaches
and is excluded from index memory measurements.

The linear search implementation does not construct
an additional index.

Benchmark results are stored in:

results/benchmark_results.csv

### Benchmark Findings

The benchmark was conducted on:

- Operating system: [Insert operating system]
- Python version: [Insert Python version]
- Full dataset size: [Insert actual word count]

| Dataset Size | Prefix | Linear (ms) | Trie (ms) | Speedup |
| --- | --- | --- | --- | --- |
| 1,000 | z | TBD | TBD | TBD |
| 10,000 | z | TBD | TBD | TBD |
| 100,000 | z | TBD | TBD | TBD |
| Full dataset | z | TBD | TBD | TBD |

The measured results show that:

[Describe the observed scaling behavior.]

[Describe the cases where Trie is faster
and where linear search is competitive.]

[Describe the construction time and memory
trade-off.]

### Limitations

The benchmark measures repeated prefix queries
on one English word dataset using five selected
prefixes.

Execution times depend on hardware, Python version,
and the operating environment.

The memory measurements represent additional
Python allocations for the Trie index rather than
the total memory usage of the application.

The system does not guarantee that Trie is faster
than linear search for every possible query.

## 4. Falsification Line

If the Trie returns a different ordered list of the
first ten matching words than a correctly computed
reference result for the same dataset and prefix,
the autocomplete contract is broken.