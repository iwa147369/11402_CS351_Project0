"""Two Sum implementations for algorithm comparison.

This module provides two approaches to solve the Two Sum problem:
- ``two_sum_array``: brute-force nested-loop approach.
- ``two_sum_hash_table``: single-pass hash table approach.
"""

from typing import Sequence


def two_sum_array(nums: Sequence[int], target: int) -> tuple[int, int]:
	"""Return indices of two values that sum to ``target`` using brute force.

	Args:
		nums: Sequence of integers to search.
		target: Desired sum of two distinct elements.

	Returns:
		A tuple ``(i, j)`` where ``nums[i] + nums[j] == target``.

	Raises:
		ValueError: If no valid pair exists.

	Example:
		>>> two_sum_array([2, 7, 11, 15], 9)
		(0, 1)

	Complexity:
		Time: O(n^2) due to checking all pairs.
		Space: O(1) auxiliary space.
	"""
	n = len(nums)
	for left_index in range(n - 1):
		for right_index in range(left_index + 1, n):
			if nums[left_index] + nums[right_index] == target:
				return left_index, right_index
	raise ValueError("No two numbers in nums add up to target")


def two_sum_hash_table(nums: Sequence[int], target: int) -> tuple[int, int]:
	"""Return indices of two values that sum to ``target`` using a hash table.

	Args:
		nums: Sequence of integers to search.
		target: Desired sum of two distinct elements.

	Returns:
		A tuple ``(i, j)`` where ``nums[i] + nums[j] == target``.

	Raises:
		ValueError: If no valid pair exists.

	Example:
		>>> two_sum_hash_table([2, 7, 11, 15], 9)
		(0, 1)

	Complexity:
		Time: O(n) average-case with constant-time hash lookups.
		Space: O(n) for the hash map.
	"""
	index_by_value: dict[int, int] = {}
	for current_index, number in enumerate(nums):
		needed = target - number
		if needed in index_by_value:
			return index_by_value[needed], current_index
		index_by_value[number] = current_index
	raise ValueError("No two numbers in nums add up to target")


def two_sum_arr(nums: Sequence[int], target: int) -> tuple[int, int]:
	"""Backward-compatible alias for ``two_sum_array``."""
	return two_sum_array(nums, target)


def two_sum_hash(nums: Sequence[int], target: int) -> tuple[int, int]:
	"""Backward-compatible alias for ``two_sum_hash_table``."""
	return two_sum_hash_table(nums, target)