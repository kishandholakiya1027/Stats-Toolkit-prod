# Python Statistics Toolkit

A robust Python library for statistical calculations.

## Features

- **Mode Calculation**: Find the most frequent value(s) in a dataset.
- **Production Ready**: Includes comprehensive tests, input validation, and clear documentation.

## Installation

```bash
pip install -r requirements.txt
```

## Running Tests

```bash
pytest
```

## Usage

```python
from app.statistics import calculate_mode

data = [1, 2, 2, 3, 4]
mode = calculate_mode(data) # [2]
```
