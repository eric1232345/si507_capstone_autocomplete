# AI Usage Log

## Session 1 - 2026-12-02

### Request

I asked ChatGPT to review my project idea and help plan the initial implementation of a search autocomplete system.

### What I Kept

- The English word dataset from GitHub.
- The comparison between linear search and Trie.
- The initial data-loading and linear search functions.

### What I Changed

I chose a simple command-line interface for the initial implementation.

### Why

This allowed me to build a working prototype and demonstrate how users enter search queries.

## Session 2 - 2026-12-02

### Request

I asked ChatGPT to review my combined project proposal and check-in against the submission requirements.

### What I Kept

- The original project topic and target grade of A.
- The description of my current implementation.

### What I Changed

I clarified the project direction and current progress.

### Why

I wanted to ensure that the check-in met the submission requirements and accurately described my progress.

## Session 3 - 2026-12-06

### Request

I asked ChatGPT to review the complete capstone requirements and suggest a development plan.

### What I Kept

- The existing dataset and linear search implementation.
- The plan to implement Trie and use pytest.
- The plan to compare algorithm performance.

### What I Changed

I expanded the project plan to include three interaction modes and more detailed performance evaluations.

### Why

These changes help the project meet the final submission requirements and work toward the target grade of A.

## Session 4 - 2026-12-06

### Request

I asked ChatGPT to help draft SPEC.md and reorganize the Python code into separate modules.

### What I Kept

- The proposed SPEC.md structure.
- The existing data-loading and linear search logic.

### What I Changed

I simplified the specification and planned to separate data loading, search algorithms, and user interaction into different modules.

### Why

This makes the project easier to understand, maintain, and test.

## Session 5 - 2026-12-06

### Request

I asked ChatGPT to help implement Trie, integrate it into the command-line interface, and design pytest tests.

### What I Kept

- The TrieNode and Trie class structure.
- The dictionary-based child node representation.
- The depth-first search approach for autocomplete.
- Separate methods for prefix search, exact word search, and prefix counting.
- The reference-based correctness tests.

### What I Changed

I adjusted the pytest configuration to match the test directory name.

### Why

Separate methods make the code modular and easy to test.

The tests verify alphabetical ordering, result limits, duplicate insertion, and nonexistent prefixes. They also catch incorrect implementations that treat every existing prefix as a complete word.

All 13 tests passed successfully.

## Session 6 - 2026-12-06

### Request

I asked ChatGPT to help design and implement a
performance benchmark comparing linear search
and Trie.

### What I Kept

- The reproducible dataset sampling approach.
- The use of multiple dataset sizes and prefixes.
- The median query timing method.
- Separate measurements for construction time
  and additional index memory.
- Reference-based correctness checks.
- CSV output for later visualization.

### What I Changed

I retained the proposed benchmark configuration,
using the prefixes a, app, computer, z, and
zzzzzzzz.

I reviewed the measured results and used them to
evaluate the performance and memory trade-offs
between the two algorithms.

### Why

I wanted to evaluate the performance trade-offs
between linear search and Trie using reproducible
experiments rather than theoretical claims alone.

Measuring execution time and memory separately
avoids including memory-tracing overhead in
the search timing results.

## Session 7 - 2026-12-06

### Request

I asked ChatGPT to help develop a Streamlit interface
that integrates the existing Trie implementation
and benchmark results.

### What I Kept

- The four-mode navigation structure.
- The reuse of existing data-loading and Trie functions.
- Resource caching for the constructed Trie.
- CSV-based performance visualizations.
- Input validation for English words and prefixes.

### What I Changed

I organized the interface into four interaction modes and simplified the layout. I also added performance charts and summary tables to make the benchmark results easier to understand and compare.

### Why

The Streamlit interface makes the system easier to use
and provides multiple ways to explore the dataset.

Resource caching avoids unnecessary Trie construction
during repeated user interactions.

The benchmark visualizations help users understand
the trade-off between search performance,
construction time, and memory usage.

## Session 8 - 2026-12-06

### Request

I asked ChatGPT to review the completed repository
against the final submission requirements and help
prepare the README, final specification, and
video demonstration.

### What I Kept

- The repository documentation structure.
- The installation and execution instructions.
- The analysis of measured benchmark results.
- The final verification checklist.
- The proposed video demonstration structure.

### What I Changed

I updated README.md with installation and execution instructions, replaced the placeholders in SPEC.md with actual benchmark results, and clarified the system's limitations. I also organized the video demonstration around the final submission requirements.

### Why

I wanted to make the project reproducible and ensure
that the specification accurately described the
implemented system.

The final verification process helps confirm that
the project can run in a newly cloned environment.