import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([3, 1, 4, 1, 5, 9, 2], [1, 1, 2, 3, 4, 5, 9]),
        ([], []),
        ([5], [5]),
        ([4, 3, 2, 1], [1, 2, 3, 4]),
        ([3, -1, 0, -2], [-2, -1, 0, 3]),
        ([2, 2, 2], [2, 2, 2]),
    ],
)
def test_bubble_sort(values, expected):
    assert bubble_sort(values) == expected


def test_bubble_sort_does_not_mutate_original_list():
    values = [3, 1, 2]

    bubble_sort(values)

    assert values == [3, 1, 2]


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([1, 2, 3], 14),
        ([], 0),
        ([5], 25),
        ([1, -2, 3], 14),
        ([0, 0, 0], 0),
    ],
)
def test_sum_of_squares(numbers, expected):
    assert sum_of_squares(numbers) == expected
