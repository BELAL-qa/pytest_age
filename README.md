# Age Checker

A simple Python project that checks whether a person's age is within an accepted range.

## Rules

- Ages from 18 to 60 (inclusive) are considered valid.
- Ages below 18 or above 60 are considered invalid.

## Technologies Used

- Python
- pytest

## Automated Tests

The project includes four test cases:

| Test Case | Input | Expected Result |
|---|---:|---|
| Below minimum age | 17 | Unvalid |
| Minimum valid age | 18 | Valid |
| Maximum valid age | 60 | Valid |
| Above maximum age | 61 | Unvalid |

## Run the Tests

Activate the virtual environment and run:

```bash
source .venv/bin/activate
pytest
```

## Project Structure

```text
pytest_age/
├── age_checker.py
├── test_age_checker.py
├── .gitignore
└── README.md
```