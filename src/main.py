"""Entry point for running Two Sum implementations.

This script demonstrates both required approaches and lets you provide input
from the command line.
"""

from __future__ import annotations

import argparse

from two_sum import two_sum_array, two_sum_hash_table


def parse_args() -> argparse.Namespace:
	"""Parse command-line arguments for Two Sum execution."""
	parser = argparse.ArgumentParser(
		description="Run brute-force and hash-table Two Sum implementations."
	)
	parser.add_argument(
		"--nums",
		type=int,
		nargs="+",
		default=[2, 7, 11, 15],
		help="Space-separated list of integers (default: 2 7 11 15)",
	)
	parser.add_argument(
		"--target",
		type=int,
		default=9,
		help="Target sum (default: 9)",
	)
	return parser.parse_args()


def main() -> None:
	"""Run and print results for both algorithm implementations."""
	args = parse_args()

	array_result = two_sum_array(args.nums, args.target)
	hash_result = two_sum_hash_table(args.nums, args.target)

	print("Input numbers:", args.nums)
	print("Target:", args.target)
	print("Brute force result (two_sum_array):", array_result)
	print("Hash table result (two_sum_hash_table):", hash_result)


if __name__ == "__main__":
	main()