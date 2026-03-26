# Deployment / Run Guide (Simple)

## Local Setup
1. Create virtual environment (optional):
	- `python -m venv .venv`
2. Activate environment
3. Install dependencies:
	- `pip install -r requirements.txt`

## Run Application
- `python src/main.py`
- Optional custom input:
  - `python src/main.py --nums 3 2 4 --target 6`

## Run Tests
- `python -m pytest -q`

## Notes
- This document intentionally omits CI/CD pipeline deployment steps.
