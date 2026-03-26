# Software Requirements Specification (SRS)

## 1. System Overview
This project solves the Two Sum problem using two approaches and allows comparison of their complexity trade-offs.

## 2. Functional Requirements
- FR-1: The system shall provide a brute-force function `two_sum_array(nums, target)`.
- FR-2: The system shall provide a hash-table function `two_sum_hash_table(nums, target)`.
- FR-3: Each function shall return two indices `(i, j)` such that `nums[i] + nums[j] == target`.
- FR-4: Functions shall raise `ValueError` when no solution exists.
- FR-5: The system shall provide a CLI entrypoint in `src/main.py` to run both implementations.

## 3. Non-Functional Requirements
- NFR-1: Code shall follow PEP 8 style.
- NFR-2: Functions shall include docstrings and complexity notes.
- NFR-3: Tests shall run with pytest.

## 4. Constraints
- Python 3.8+ environment
- No GUI/web interface
- CI/CD details are not part of this document
