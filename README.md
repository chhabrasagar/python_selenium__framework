# Selenium Automation Framework

This is a professional Selenium automation framework built using pytest and following the Page Object Model (POM) pattern. It includes all essential features for scalable and maintainable UI automation.

## Key Features

1. Page Object Model (POM)
2. Explicit waits & improved error handling
3. Multi-browser support (Chrome, Firefox)
4. Headless execution
5. Automatic screenshots on failure
6. Logging support
7. Centralized configuration
8. Test markers (smoke, regression)
9. Parallel execution with pytest-xdist

## Setup Instructions

### Prerequisites

- Python 3.8+
- pip installed

### Installation

1. Navigate to project:
   ```bash
   cd selenium_automation_framework
   ```

2. Create virtual environment:
   ```bash
   python3 -m venv venv
   ```

3. Activate venv:
   
   **Windows:**
   ```bash
   venv\Scripts\activate
   ```
   
   **Mac/Linux:**
   ```bash
   source venv/bin/activate
   ```

4. Install dependencies:
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

5. (Optional) Create `.env` file in project root:
   ```
   BROWSER=chrome
   HEADLESS=false
   BASE_URL=https://www.facebook.com/
   ```

## How to Run Tests

### Run all tests:
```bash
pytest
```

### Run specific file:
```bash
pytest tests/test_login_positive.py
```

### Run specific test:
```bash
pytest tests/test_login_positive.py::TestLoginPositive::test_valid_login
```

### Run with marker:
```bash
pytest -m smoke
```

### Run multiple markers:
```bash
pytest -m "smoke or regression"
```

### Parallel execution:
```bash
pytest -n 4
```

### Generate HTML report:
```bash
pytest --html=report.html --self-contained-html
```