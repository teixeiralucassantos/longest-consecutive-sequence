import random

from longest_consecutive_sequence import longest_consecutive_sequence


def _brute_force(numbers):
    values = set(numbers)
    longest = 0
    for value in values:
        length = 1
        current = value
        while current + 1 in values:
            current += 1
            length += 1
        longest = max(longest, length)
    return longest


class TestLongestConsecutiveSequence:
    def test_a_classic_example(self):
        assert longest_consecutive_sequence([100, 4, 200, 1, 3, 2]) == 4

    def test_a_fully_consecutive_shuffled_run(self):
        assert longest_consecutive_sequence([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]) == 9

    def test_an_empty_list(self):
        assert longest_consecutive_sequence([]) == 0

    def test_a_single_value(self):
        assert longest_consecutive_sequence([5]) == 1

    def test_duplicates_do_not_inflate_the_run_length(self):
        assert longest_consecutive_sequence([1, 2, 0, 1]) == 3

    def test_negative_numbers(self):
        assert longest_consecutive_sequence([-1, -2, -3, 0, 1]) == 5


class TestRandomStressAgainstBruteForce:
    def test_many_random_lists_match_an_o_n_squared_reference(self):
        """The core correctness property: the O(n) "only start a
        walk from a true run start" approach must find the same
        longest run length as a brute-force approach that walks
        forward from every distinct value - confirming no run is
        missed or double-counted by the start-detection check."""
        rng = random.Random(1)
        for _ in range(150):
            n = rng.randint(0, 40)
            numbers = [rng.randint(-50, 50) for _ in range(n)]
            assert longest_consecutive_sequence(numbers) == _brute_force(numbers)
