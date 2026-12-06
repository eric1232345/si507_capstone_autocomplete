# Search Autocomplete System - Specification

## 1. System Claims

This project is an English word autocomplete system that
allows users to explore a large English word dataset.

The Streamlit interface provides four interaction modes:

1. Prefix Search: Return up to 10 words that start with
   the given prefix, in alphabetical order.
2. Exact Word Search: Check whether a complete word
   exists in the dataset.
3. Prefix Statistics: Count all words that start with
   a given prefix.
4. Algorithm Comparison: Compare the performance of
   linear search and Trie across different dataset sizes.

The interface removes leading and trailing whitespace
and converts user input to lowercase. Empty inputs and
inputs containing non-English letters will be rejected.

If no matching words exist, prefix search returns an
empty list, exact word search returns False, and prefix
statistics returns zero.

The system provides a Streamlit interface with four
interaction modes and a command-line interface with
three word exploration modes.

The Streamlit interface also displays previously
measured benchmark results for different dataset
sizes and search prefixes.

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

The system:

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

For autocomplete, O(P + V) describes the node traversal
cost. Constructing intermediate strings can add up to
O(VL) time in the worst case.

Each node has at most 26 children, so sorting child
characters has a bounded cost.

Prefix counting visits the entire matching subtree,
while autocomplete stops after collecting ten results.

### Evaluation Plan

The two approaches will be evaluated using dataset
sizes of 1,000, 10,000, 100,000, and 370,105 words.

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

The full dataset contains 370,105 unique words.

The following table reports the measured prefix search
performance for the prefix "z".

| Dataset Size | Prefix | Linear (ms) | Trie (ms) | Speedup |
| --- | --- | --- | --- | --- |
| 1,000 | z | 0.056223 | 0.004427 | 12.70x |
| 10,000 | z | 0.568077 | 0.011753 | 48.33x |
| 100,000 | z | 6.245367 | 0.009223 | 677.13x |
| 370,105 | z | 20.360877 | 0.008517 | 2390.71x |

The results show that linear search becomes slower
as the dataset grows for the prefix "z".
Trie search remains much faster because it can
locate the prefix without scanning unrelated words.

However, Trie is not faster for every query.
On the full dataset, linear search takes approximately
0.001160 ms for the prefix "a", while Trie takes
0.004483 ms. Linear search can stop early because
matching words appear near the beginning of the list.

For the nonexistent prefix "zzzzzzzz", linear search
takes approximately 20.345580 ms, while Trie takes
0.000197 ms. Trie can stop when a required character
branch does not exist.

### Construction Time and Memory Trade-off

| Dataset Size | Trie Build Time (ms) | Additional Memory (MiB) |
| --- | --- | --- |
| 1,000 | 2.18 | 1.64 |
| 10,000 | 34.82 | 13.20 |
| 100,000 | 387.87 | 89.03 |
| 370,105 | 1064.68 | 227.74 |

Trie requires approximately 1.06 seconds of construction
time and 227.74 MiB of additional retained Python
allocations for the full dataset.

This demonstrates a space-time trade-off. Trie is
particularly useful when many prefix queries are
performed after the initial index construction.

Linear search may be preferable when only a small
number of queries are needed, when matching words
are found early, or when additional memory is limited.

All benchmark measurements are available in
results/benchmark_results.csv.

### Practical Performance Implications

On the full dataset, searching for the prefix "z"
takes approximately 20.36 ms using linear search
and 0.0085 ms using Trie.

For an illustrative workload of 100 sequential
queries per second, the available search time
is approximately 10 ms per query.

The measured linear search time for this prefix
exceeds that budget, while Trie remains below it.

This is an illustrative workload rather than a
measured application-level throughput guarantee.

The approximate break-even point can be estimated as:

Q = Build Time / (Linear Search Time - Trie Search Time)

Using the recorded results for prefix "z", the
estimated break-even point is approximately 52.31
queries.

Therefore, under the assumption of repeated queries
with the same measured costs, Trie becomes more
time-efficient after approximately 53 queries,
including the initial construction cost.

This analysis excludes shared data-loading costs,
web interface overhead, and additional memory costs.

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

The system returns suggestions in alphabetical order
rather than ranking them by word frequency or relevance.

The benchmark measures prefix autocomplete performance,
not exact word search or prefix counting performance.

The Streamlit interface uses cached resources to avoid
rebuilding the Trie after each user interaction.

The interface accepts submitted text queries rather
than guaranteeing real-time suggestions after every
individual keystroke.

Suggestions are ordered alphabetically, not by word
frequency or relevance.

The benchmark evaluates prefix autocomplete performance
rather than exact word search or prefix counting.

The interface accepts submitted text queries and does
not guarantee suggestions after every individual
keystroke.

Trie uses recursive traversal, which may encounter
Python's recursion depth limit for extremely long
strings.

## 4. Falsification Line

If the Trie returns a different ordered list of the
first ten matching words than a correctly computed
reference result for the same dataset and prefix,
the autocomplete contract is broken.