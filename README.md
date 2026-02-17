# Python Statistics Toolkit

A robust, production-ready Python library for statistical calculations, starting with high-performance mode detection.

## 🚀 Features

- **Multimodal Support**: Returns all values that appear with maximum frequency.
- **Data Agnostic**: works with numbers, strings, or any hashable Python objects.
- **Robust Error Handling**: Specific exceptions for empty datasets or invalid types.
- **High Performance**: $O(n)$ time complexity using `collections.Counter`.
- **Fully Tested**: 100% branch coverage with edge cases.

## 📁 Project Structure

```text
document/
├── app/
│   ├── __init__.py
│   └── statistics.py    # Core logic & custom exceptions
├── tests/
│   ├── __init__.py
│   └── test_statistics.py # Comprehensive test suite
├── main.py              # Demo script (how to use)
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

### Run the Demo
See the library in action with various datasets:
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
from app.statistics import calculate_mode

# Single mode
calculate_mode([1, 2, 2, 3]) # -> [2]

# Multimodal (Multiple modes)
calculate_mode(["A", "A", "B", "B", "C"]) # -> ["A", "B"]

# Error Handling
try:
    calculate_mode([])
except Exception as e:
    print(e) # "Cannot calculate mode of an empty dataset."
```

## 🧪 Development

All code follows PEP 8 standards and uses Python type hinting for better maintainability.
