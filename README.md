# longest-consecutive-sequence

Finding the length of the longest run of consecutive integers in
an unsorted list, built entirely from scratch in O(n) time via a
hash set - deliberately avoiding the more obvious O(n log n)
sorting approach.

## Decisions worth knowing

- **The key trick for O(n) overall: a value is only treated as the
  *start* of a run if `value - 1` is not present in the set.**
  Every value that genuinely starts a run gets examined exactly
  once as a start; every other value is skipped immediately rather
  than being walked from. Without this check, a single run of
  length k would be re-walked from every one of its k members,
  costing O(k) each time and degrading the whole algorithm to
  O(n²) on a list that is one giant consecutive run.
- **Putting every value into a set first gives O(1) average-case
  membership checks**, which is what makes "walk forward checking
  `current + 1 in values`" cheap - the alternative (searching a
  sorted list or array for the next value) would cost O(log n) or
  O(n) per step.
- **Duplicates are implicitly handled by converting to a set up
  front** - `[1, 1, 2]` and `[1, 2]` produce identical results,
  since a duplicate value contributes nothing new to either the
  set or any run's length.

## Usage

```python
from longest_consecutive_sequence import longest_consecutive_sequence

longest_consecutive_sequence([100, 4, 200, 1, 3, 2])  # 4 (the run 1,2,3,4)
```

## Tests

`pytest` (7 tests) plus an end-to-end demo: an out-of-order
invoice-numbering batch-detection scenario, duplicate handling,
negative numbers, degenerate cases, and 150 random lists matched
against a brute-force O(n²) reference.

- `test_many_random_lists_match_an_o_n_squared_reference` is the
  strongest available correctness check - confirming the "only
  start a walk from a true run start" optimization never misses
  or double-counts a run compared to walking forward from every
  distinct value.

## Known limitations

- Only works with hashable, totally-ordered values where `+1` is
  meaningful (practically: integers); it is not meant for floats
  or other types where "consecutive" has no clear meaning.
- Returns only the *length* of the longest run, not the run's
  actual starting value or its full contents; a caller needing the
  run itself would need to adapt the walk loop to record values
  rather than just counting them.
