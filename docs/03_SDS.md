# Software Design Specification (SDS)

## 1. Architecture
Simple 2-module Python design:
- `src/two_sum.py`: business logic for algorithms
- `src/main.py`: CLI runner and output display

## 2. Component Design

### 2.1 `two_sum_array(nums, target)`
- Strategy: nested loops over all pairs
- Output: tuple `(i, j)`
- Complexity: Time `O(n^2)`, Space `O(1)`

### 2.2 `two_sum_hash_table(nums, target)`
- Strategy: one-pass hash map storing seen values and indices
- Output: tuple `(i, j)`
- Complexity: Time `O(n)`, Space `O(n)`

### 2.3 `main.py`
- Parses `--nums` and `--target`
- Executes both methods
- Prints results for comparison

## 3. Error Handling
- If no pair exists, functions raise `ValueError`.
