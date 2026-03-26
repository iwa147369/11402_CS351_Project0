# Acceptance Tests

## AT-1 Brute Force Basic
- Given `nums=[2,7,11,15]`, `target=9`
- When `two_sum_array` is called
- Then returned indices point to values summing to 9

## AT-2 Hash Table Basic
- Given `nums=[2,7,11,15]`, `target=9`
- When `two_sum_hash_table` is called
- Then returned indices point to values summing to 9

## AT-3 Duplicate Values
- Given `nums=[3,3]`, `target=6`
- When either algorithm is called
- Then a valid pair of distinct indices is returned

## AT-4 No Solution
- Given `nums=[1,2,3]`, `target=100`
- When either algorithm is called
- Then `ValueError` is raised

## AT-5 CLI Execution
- Given default arguments
- When running `python src/main.py`
- Then both algorithm results are printed
