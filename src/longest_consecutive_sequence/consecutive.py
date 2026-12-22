"""Finding the length of the longest run of consecutive integers
in an unsorted list, built from scratch in O(n) time via a hash
set - deliberately avoiding the O(n log n) sorting approach that
would otherwise be the obvious solution."""

from __future__ import annotations

__all__ = ["longest_consecutive_sequence"]


def longest_consecutive_sequence(numbers: list[int]) -> int:
    """Returns the length of the longest run of consecutive
    integers (e.g. `[4, 5, 6, 7]`) that can be formed from the
    values in `numbers`, considered as a set (duplicates and order
    don't matter).

    Putting every value into a set first gives O(1) membership
    checks. The key trick for O(n) overall: a value is only
    treated as the *start* of a sequence if `value - 1` is not in
    the set - every value that genuinely starts a run is examined
    exactly once as a start, and every other value is skipped
    immediately rather than re-walked from. Without that check, a
    run of length k examined from every one of its k values would
    cost O(k) each time, degrading to O(n^2) on a single huge run.
    """
    values = set(numbers)
    longest = 0

    for value in values:
        if value - 1 in values:
            continue

        length = 1
        current = value
        while current + 1 in values:
            current += 1
            length += 1

        longest = max(longest, length)

    return longest
