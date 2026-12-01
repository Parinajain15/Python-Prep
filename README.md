# Python & DSA Interview Engineering

A structured, pattern-driven Python 3 repository built for technical interview readiness and algorithmic problem-solving. Every solution prioritizes optimal time and space complexity ($O(n)$ / $O(n \log n)$), clean idiomatic Python, and explicit edge-case handling rather than brute-force shortcuts.

---

## Core Engineering Principles

- **Complexity-First Design:** Replacing quadratic $O(n^2)$ nested scans with single-pass $O(n)$ hash lookups, sliding windows, and two-pointer traversals.
- **Pythonic Memory & Hashing:** Leveraging `set` for $O(1)$ membership checks, immutable `str`/`tuple` keys for dictionary bucketing, and in-place state tracking to achieve $O(1)$ auxiliary space where possible.
- **Pattern Mastery Over Memorization:** Organized by underlying algorithmic paradigms so solutions transfer directly to unseen interview variants.

---

## Curriculum & Problem Index

### 1. Arrays & Hashing (`01_arrays_hashing/`)
| Problem | File | Pattern / Technique | Time | Space |
| :--- | :--- | :--- | :---: | :---: |
| Frequency Counter | `01_frequency_counter.py` | Hash Map Aggregation | $O(n)$ | $O(n)$ |
| Find Duplicates | `02_find_duplicates.py` | Hash Set Membership | $O(n)$ | $O(n)$ |
| Two Sum | `03_two_sum.py` | Single-Pass Complement Lookup | $O(n)$ | $O(n)$ |
| Second Largest Element | `04_second_largest.py` | Single-Pass Dual-Variable Tracking | $O(n)$ | $O(1)$ |

### 2. Strings & Two Pointers (`02_strings_two_pointers/`)
| Problem | File | Pattern / Technique | Time | Space |
| :--- | :--- | :--- | :---: | :---: |
| Valid Palindrome | `01_valid_palindrome.py` | Converging Two Pointers | $O(n)$ | $O(1)$ |
| Reverse Words in a String | `02_reverse_string_words.py` | Tokenization & Pointer Reversal | $O(n)$ | $O(n)$ |
| Valid Anagram | `03_valid_anagram.py` | Character Frequency Map | $O(n)$ | $O(1)$ |
| First Unique Character | `04_first_unique_char.py` | Two-Pass Frequency Indexing | $O(n)$ | $O(1)$ |

### 3. Stacks & Sliding Window (`03_stacks_sliding_window/`)
| Problem | File | Pattern / Technique | Time | Space |
| :--- | :--- | :--- | :---: | :---: |
| Valid Parentheses | `01_valid_parentheses.py` | LIFO Stack & Bracket Mapping | $O(n)$ | $O(n)$ |
| Max Sum Subarray of Size $K$ | `02_max_sum_subarray_k.py` | Fixed-Size Sliding Window | $O(n)$ | $O(1)$ |
| Longest Substring Without Repeats | `03_longest_unique_substring.py` | Dynamic Sliding Window + Set | $O(n)$ | $O(n)$ |

### 4. Python Core & Sorting (`04_python_core/`)
| Problem | File | Pattern / Technique | Time | Space |
| :--- | :--- | :--- | :---: | :---: |
| Missing Number | `01_missing_number.py` | Gauss Summation Formula | $O(n)$ | $O(1)$ |
| Deduplicate Preserving Order | `02_deduplicate_preserve_order.py` | Hash Set Guard + Ordered Append | $O(n)$ | $O(n)$ |
| Group Anagrams | `03_group_anagrams.py` | Canonical Sorted Key + Dict Bucketing | $O(n \cdot k \log k)$ | $O(n \cdot k)$ |
| Merge Intervals | `04_merge_intervals.py` | Interval Sorting + Greedy Boundary Merge | $O(n \log n)$ | $O(n)$ |

### 5. Language Foundations & CLI Mini-Projects (`basics/`)
- **Core Modules:** Variables, data types, type casting, I/O, string operations, operators, conditionals, loops, collections (`list`, `tuple`, `set`, `dict`), and modular functions.
- **CLI Calculator (`calculator.py`):** Menu-driven arithmetic engine with input validation and explicit zero-division error handling.
- **Number Guessing Game (`guessing_game.py`):** Interactive loop-driven game utilizing Python's `random` module and state tracking.

---

## Repository Layout

```text
Python-Practice/
├── 01_arrays_hashing/          # O(1) lookup patterns & single-pass array scans
├── 02_strings_two_pointers/    # In-place pointer traversal & character frequency maps
├── 03_stacks_sliding_window/   # LIFO state validation & contiguous subarray windows
├── 04_python_core/             # Hashing internals, deduplication, & interval sorting
├── basics/                     # Foundational syntax exercises & interactive CLI tools
└── README.md
