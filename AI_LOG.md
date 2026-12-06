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

I selected representative prefixes, including a, m, z, and nonexistent prefixes, to evaluate search performance under different conditions. I also adjusted the dataset sizes and timing repetitions to make the comparison more reliable.

### Why

I wanted to evaluate the performance trade-offs
between linear search and Trie using reproducible
experiments rather than theoretical claims alone.

Measuring execution time and memory separately
avoids including memory-tracing overhead in
the search timing results.