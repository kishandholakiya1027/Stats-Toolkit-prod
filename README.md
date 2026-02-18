# Python Statistics Toolkit

A robust, production-ready Python library for statistical calculations, starting with high-performance mode detection.

## 🚀 Features

- **Multimodal Support**: Returns all values that appear with maximum frequency.
- **Descriptive Statistics**: Calculate Mean, Median, Variance, and Standard Deviation.
- **AI Insights**: Ask natural language questions about your dataset.
- **Data Agnostic**: Works with numbers, strings, or mixed sets (for mode/count).
- **Robust Error Handling**: Specific exceptions for empty datasets or invalid types.
- **Fully Tested**: 100% test pass rate with coverage for edge cases.

## 📁 Project Structure

```text
document/
├── app/
│   ├── __init__.py
│   ├── statistics.py    # Core logic & custom exceptions
│   └── api.py           # FastAPI backend
├── static/
│   └── index.html       # Premium Web UI (HTML/CSS/JS)
├── tests/
│   ├── __init__.py
│   ├── test_statistics.py # Unit tests for core logic
│   └── test_api.py        # Integration tests for API
├── main.py              # CLI Demo script
├── requirements.txt     # Project dependencies
├── .gitignore           # Python-specific ignore rules
└── README.md            # You are here!
```

## 🛠️ Setup & Installation

### 1. Prerequisites
Ensure you have Python 3.8+ installed.

### 2. Environment Setup (Recommended)
```bash
python3 -m venv venv
source venv/bin/activate  # On Linux/macOS
# venv\Scripts\activate   # On Windows
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

## 🏃 Running the Project

### Start the Web UI
Launch the premium web interface:
```bash
python3 -m app.api
```
The application will be available at [http://localhost:8000](http://localhost:8000).

### Run the CLI Demo
```bash
python3 main.py
```

### Run Tests
Validate the implementation against all edge cases:
```bash
python3 -m pytest
```

## 📖 Usage Example

```python
from app.statistics import calculate_all_stats

# Get all metrics at once
data = [1, 2, 2, 3]
stats = calculate_all_stats(data)
# stats = {
#     "mean": 2.0,
#     "median": 2.0,
#     "modes": [2],
#     "std_dev": 0.816,
#     "size": 4,
#     ...
# }

# Natural Language Query (AI Insights)
from app.statistics import process_prompt
answer = process_prompt(data, "What is the average?")
# answer = "The arithmetic mean (average) is 2.00."
```

## 🧪 Development

All code follows PEP 8 standards and uses Python type hinting for better maintainability.
