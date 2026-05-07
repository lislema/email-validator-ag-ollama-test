# 📧 Email Validator Pro

A lightweight, robust Python utility designed to validate email addresses using regular expressions. This project ensures high reliability through a comprehensive test suite and strict adherence to 100% code coverage.

## 🚀 Features

- **Regex-based Validation**: Ensures email formats adhere to standard naming conventions.
- **Unit Tested**: Full test suite covering edge cases (invalid domains, missing `@` symbols, etc.).
- **Coverage Tracked**: Integrated with `pytest-cov` to ensure every line of code is verified.
- **CI/CD Integrated**: GitHub Actions automated linting, security scanning, and testing.

## 🛡️ Security

This project uses **Bandit** for automated security scanning. Bandit finds common security issues in Python code. You can run it locally:

```bash
pip install bandit
bandit -r .
```

## 🛠️ Installation

Follow these steps to set up the project locally:

## Setting up Antigravity to work with Ollama

[ExampleAntigravityUsingOllama.md](./ExampleAntigravityUsingOllama.md)


### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/email-validator.git
cd email-validator
```

### 2. Set Up Virtual Environment

It is recommended to use a virtual environment to keep dependencies isolated.

**Windows:**
```bash
python -m venv venv
.\venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install pytest pytest-cov
```

## 📖 Usage

You can import the `validate_email` function into your own Python projects:

```python
from email_validator import validate_email

# Test cases
emails = ["hello@world.com", "invalid-email@com", "user@domain.org", "test@.com"]

for email in emails:
    if validate_email(email):
        print(f"✅ {email} is valid!")
    else:
        print(f"❌ {email} is invalid.")
```

## 🧪 Testing & Coverage

This project uses `unittest` for the test logic and `pytest` for the execution and coverage reporting.

### Run Unit Tests

To run the tests and see the detailed results:

```bash
pytest test_email_validator.py
```

### Generate Coverage Report

To check if the code is fully tested, run:

```bash
pytest --cov=email_validator test_email_validator.py
```

### Coverage Results

The project currently maintains a perfect coverage score:

| Module | Stmts | Miss | Cover |
| :--- | :--- | :--- | :--- |
| `email_validator.py` | 6 | 0 | **100%** |
| **Total** | **6** | **0** | **100%** |

## 📁 Project Structure

```text
├── venv/                   # Virtual environment (ignored by git)
├── email_validator.py       # Core logic (Regex function)
├── test_email_validator.py  # Unittest suite
└── README.md               # Project documentation
```

## 📜 License

Distributed under the MIT License. See `LICENSE` for more information.
