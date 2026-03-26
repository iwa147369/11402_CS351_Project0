"""Test cases for Two Sum implementations."""

import pytest

from src.two_sum import two_sum_array, two_sum_hash_table


def assert_valid_pair(nums: list[int], target: int, result: tuple[int, int]) -> None:
    """Assert result points to two distinct indices summing to target."""
    left_index, right_index = result

    assert left_index != right_index
    assert 0 <= left_index < len(nums)
    assert 0 <= right_index < len(nums)
    assert nums[left_index] + nums[right_index] == target


@pytest.mark.parametrize(
    "nums,target",
    [
        ([2, 7, 11, 15], 9),
        ([-3, 4, 3, 90], 0),
        ([3, 2, 4], 6),
        ([3, 3], 6),
    ],
)
def test_two_sum_array_normal_and_edge_cases(nums: list[int], target: int) -> None:
    result = two_sum_array(nums, target)
    assert_valid_pair(nums, target, result)


@pytest.mark.parametrize(
    "nums,target",
    [
        ([2, 7, 11, 15], 9),
        ([-3, 4, 3, 90], 0),
        ([3, 2, 4], 6),
        ([3, 3], 6),
    ],
)
def test_two_sum_hash_table_normal_and_edge_cases(nums: list[int], target: int) -> None:
    result = two_sum_hash_table(nums, target)
    assert_valid_pair(nums, target, result)


def test_two_sum_minimum_array_size() -> None:
    nums = [1, 9]
    target = 10

    assert_valid_pair(nums, target, two_sum_array(nums, target))
    assert_valid_pair(nums, target, two_sum_hash_table(nums, target))


def test_two_sum_boundary_large_array() -> None:
    nums = list(range(10000))
    target = 19997

    assert_valid_pair(nums, target, two_sum_array(nums, target))
    assert_valid_pair(nums, target, two_sum_hash_table(nums, target))


def test_two_sum_boundary_extreme_integers() -> None:
    max_int = 2**31 - 1
    min_int = -(2**31)
    nums = [max_int, 1, min_int, -1]

    assert_valid_pair(nums, max_int + 1, two_sum_array(nums, max_int + 1))
    assert_valid_pair(nums, max_int + 1, two_sum_hash_table(nums, max_int + 1))
    assert_valid_pair(nums, min_int - 1, two_sum_array(nums, min_int - 1))
    assert_valid_pair(nums, min_int - 1, two_sum_hash_table(nums, min_int - 1))


def test_two_sum_raises_when_no_solution() -> None:
    nums = [1, 2, 3]
    target = 100

    with pytest.raises(ValueError):
        two_sum_array(nums, target)

    with pytest.raises(ValueError):
        two_sum_hash_table(nums, target)
