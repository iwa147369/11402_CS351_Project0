# Project 0 - Two Sum

Given an array of integers `nums` and an integer `target`, return the indices of the two numbers that add up to the target. You may assume each input has exactly one solution, and you cannot use the same element twice.

## Implementations

### TwoSumArray: Brute Force Approach
Nested loops to check all pairs.
- **Time Complexity**: O(n²)
- **Space Complexity**: O(1)

### TwoSumHashTable: Optimized Approach
Hash table to store complements for single-pass lookup.
- **Time Complexity**: O(n)
- **Space Complexity**: O(n)

## Requirements

### Core Implementation
- Implement `two_sum_array()` function using brute force approach
- Implement `two_sum_hash_table()` function using hash table optimization
- Both functions should accept a list of integers and a target integer
- Return indices as a list or tuple of two integers

### Testing
- Create comprehensive test cases covering:
    - **Normal cases**: Arrays with positive/negative integers
    - **Edge cases**: Minimum array size (2 elements), duplicate values
    - **Boundary cases**: Large arrays, extreme integer values
- Use pytest framework for test execution

### Code Quality
- Write clean, readable code with meaningful variable names
- Include docstrings for all functions explaining parameters, returns, and logic
- Add inline comments explaining complex logic
- Follow PEP 8 style guidelines

### Documentation
- Document time and space complexity for each approach with explanations
- Include usage examples in docstrings

### CI/CD
- Set up GitHub Actions workflow for automated testing
- Run tests automatically on push and pull requests
- Configure pytest to generate coverage reports

### Containerization
- Create Dockerfile with Python environment
- Include test execution in Docker build process
- Ensure all dependencies are specified in requirements.txt

