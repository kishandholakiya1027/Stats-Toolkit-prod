from collections import Counter
from typing import List, Any, Union, Dict
import math

class StatisticsError(Exception):
    """Base exception for statistics calculations."""
    pass

def calculate_mode(data: List[Any]) -> List[Any]:
    """
    Calculates the statistical mode(s) of a dataset.
    
    The mode is the value that appears most frequently in the dataset.
    If there are multiple values with the same maximum frequency, 
    all of them are returned (multimodal).
    
    Args:
        data: A list of values (numbers, strings, etc.) to evaluate.
        
    Returns:
        A list of values that appear most frequently.
        
    Raises:
        StatisticsError: If the input data is empty.
        TypeError: If the input is not a list or iterable.
    """
    if not isinstance(data, (list, tuple)):
        raise TypeError("Input data must be a list or tuple.")
    
    if len(data) == 0:
        raise StatisticsError("Cannot calculate mode of an empty dataset.")
    
    counts = Counter(data)
    max_count = max(counts.values())
    
    # Extract all values that have the max frequency
    modes = [val for val, count in counts.items() if count == max_count]
    
    return modes

def _ensure_numeric(data: List[Any], func_name: str) -> List[float]:
    """Helper to ensure all items in the dataset are numbers."""
    try:
        return [float(x) for x in data]
    except (ValueError, TypeError):
        raise StatisticsError(f"Cannot calculate {func_name} on non-numeric data.")

def calculate_mean(data: List[Any]) -> float:
    """Calculates the arithmetic mean of a dataset."""
    numeric_data = _ensure_numeric(data, "mean")
    if not numeric_data:
        raise StatisticsError("Cannot calculate mean of an empty dataset.")
    return sum(numeric_data) / len(numeric_data)

def calculate_median(data: List[Any]) -> float:
    """Calculates the median of a dataset."""
    numeric_data = sorted(_ensure_numeric(data, "median"))
    if not numeric_data:
        raise StatisticsError("Cannot calculate median of an empty dataset.")
    n = len(numeric_data)
    mid = n // 2
    if n % 2 == 0:
        return (numeric_data[mid - 1] + numeric_data[mid]) / 2
    return numeric_data[mid]

def calculate_variance(data: List[Any]) -> float:
    """Calculates the sample variance of a dataset."""
    numeric_data = _ensure_numeric(data, "variance")
    n = len(numeric_data)
    if n < 2:
        raise StatisticsError("Variance requires at least two data points.")
    avg = sum(numeric_data) / n
    return sum((x - avg) ** 2 for x in numeric_data) / (n - 1)

def calculate_std_dev(data: List[Any]) -> float:
    """Calculates the sample standard deviation of a dataset."""
    return math.sqrt(calculate_variance(data))

def calculate_percentile(data: List[Any], percentile: float) -> float:
    """
    Calculates the P-th percentile of a dataset (0 <= P <= 100).
    Uses linear interpolation (similar to numpy.percentile default).
    """
    numeric_data = sorted(_ensure_numeric(data, "percentile"))
    if not numeric_data:
        raise StatisticsError("Cannot calculate percentile of an empty dataset.")
    if not (0 <= percentile <= 100):
        # We raise StatisticsError or ValueError? 
        # For consistency with other generic errors, maybe keep it simple, 
        # but ValueError is more appropriate for invalid arg.
        raise ValueError("Percentile must be between 0 and 100.")

    n = len(numeric_data)
    if n == 1:
        return numeric_data[0]

    # Index in 0-based array
    k = (n - 1) * (percentile / 100)
    f = math.floor(k)
    c = math.ceil(k)
    
    if f == c:
        return numeric_data[int(k)]
    
    d0 = numeric_data[int(f)] * (c - k)
    d1 = numeric_data[int(c)] * (k - f)
    return d0 + d1

def calculate_iqr(data: List[Any]) -> float:
    """Calculates the Interquartile Range (IQR) of a dataset."""
    q1 = calculate_percentile(data, 25)
    q3 = calculate_percentile(data, 75)
    return q3 - q1

def calculate_all_stats(data: List[Any]) -> Dict[str, Any]:
    """Calculates all available statistical metrics for a dataset."""
    stats = {
        "size": len(data),
        "unique_count": len(set(data)),
    }
    
    # Frequency based
    try:
        stats["modes"] = calculate_mode(data)
    except StatisticsError:
        stats["modes"] = None

    # Numeric based
    try:
        stats["mean"] = calculate_mean(data)
        stats["median"] = calculate_median(data)
        stats["variance"] = calculate_variance(data)
        stats["std_dev"] = calculate_std_dev(data)
        
        # New Metrics
        stats["min"] = min(data)
        stats["max"] = max(data)
        stats["q1"] = calculate_percentile(data, 25)
        stats["q3"] = calculate_percentile(data, 75)
        stats["iqr"] = stats["q3"] - stats["q1"]
        
    except (StatisticsError, ValueError):
        stats["mean"] = stats["median"] = stats["variance"] = stats["std_dev"] = None
        stats["min"] = stats["max"] = stats["q1"] = stats["q3"] = stats["iqr"] = None
        
    return stats

def process_prompt(data: List[Any], prompt: str) -> str:
    """
    Interprets a natural language prompt about the dataset and returns a textual answer.
    
    Supported queries:
    - "mode", "most frequent", "popular"
    - "count for [value]", "how many [value]"
    - "unique", "distinct"
    - "size", "total items"
    """
    if not data:
        return "The dataset is empty, so I can't perform any analysis."

    prompt_low = prompt.lower()
    counts = Counter(data)
    
    # Check for mode-related queries
    if any(word in prompt_low for word in ["mode", "most frequent", "popular"]):
        try:
            modes = calculate_mode(data)
            if len(modes) == 1:
                return f"The most frequent item is '{modes[0]}', appearing {counts[modes[0]]} times."
            else:
                formatted_modes = ", ".join(f"'{m}'" for m in modes)
                return f"There are multiple modes: {formatted_modes}. Each appears {counts[modes[0]]} times."
        except StatisticsError:
            return "Cannot calculate the mode of this dataset."
            
    # Check for unique items
    if any(word in prompt_low for word in ["unique", "distinct", "different"]):
        unique_count = len(counts)
        return f"There are {unique_count} unique items in this dataset."

    # Check for dataset size
    if any(word in prompt_low for word in ["size", "total items", "total count", "many items", "length", "lenth", "number of items"]):
        return f"The dataset contains a total of {len(data)} items."

    # Check for specific value counts
    if "how many" in prompt_low or "count for" in prompt_low or "count" in prompt_low:
        # Check alphabetical keys first (longer strings first to avoid partial matches)
        sorted_keys = sorted([str(k) for k in counts.keys()], key=len, reverse=True)
        for key_str in sorted_keys:
            if key_str.lower() in prompt_low:
                # Find the original key
                orig_key = next(k for k in counts.keys() if str(k) == key_str)
                return f"The value '{orig_key}' appears {counts[orig_key]} times in the dataset."
        
        # If they just said "count" without a value that exists in the dataset
        if "total count" not in prompt_low and "count" in prompt_low:
             return "I couldn't identify the specific value you're asking the count for. Try 'how many [value]?'"

    # Check for mean/average
    if any(word in prompt_low for word in ["mean", "average", "avg"]):
        try:
            val = calculate_mean(data)
            return f"The arithmetic mean (average) is {val:.2f}."
        except StatisticsError as e:
            return str(e)

    # Check for median
    if "median" in prompt_low:
        try:
            val = calculate_median(data)
            return f"The median value is {val:.2f}."
        except StatisticsError as e:
            return str(e)

    # Check for standard deviation / variance
    if "standard deviation" in prompt_low or "std dev" in prompt_low:
        try:
            val = calculate_std_dev(data)
            return f"The sample standard deviation is {val:.4f}."
        except StatisticsError as e:
            return str(e)

    if "variance" in prompt_low:
        try:
            val = calculate_variance(data)
            return f"The sample variance is {val:.4f}."
        except StatisticsError as e:
            return str(e)

    # Check for distribution/all stats
    if any(word in prompt_low for word in ["all stats", "summary", "overview", "distribution", "summey"]):
        stats = calculate_all_stats(data)
        res = [f"Dataset Summary ({stats['size']} items):"]
        if stats['mean'] is not None:
            res.append(f"- Mean: {stats['mean']:.2f}")
            res.append(f"- Median: {stats['median']:.2f}")
            res.append(f"- Std Dev: {stats['std_dev']:.2f}")
        res.append(f"- Unique items: {stats['unique_count']}")
        if stats['modes']:
            res.append(f"- Mode(s): {', '.join(map(str, stats['modes']))}")
        if stats.get('iqr') is not None:
            res.append(f"- IQR: {stats['iqr']:.2f} (Q1: {stats['q1']:.2f}, Q3: {stats['q3']:.2f})")
        return "\n".join(res)

    # Check for IQR / Quartiles
    if "iqr" in prompt_low or "interquartile range" in prompt_low:
        try:
            val = calculate_iqr(data)
            return f"The Interquartile Range (IQR) is {val:.2f}."
        except StatisticsError as e:
            return str(e)

    if "quartile" in prompt_low:
        try:
            q1 = calculate_percentile(data, 25)
            q2 = calculate_percentile(data, 50)
            q3 = calculate_percentile(data, 75)
            return f"The quartiles are: Q1={q1:.2f}, Q2={q2:.2f} (Median), Q3={q3:.2f}."
        except StatisticsError as e:
            return str(e)
            
    # Check for specific percentile
    if "percentile" in prompt_low:
        # Simple extraction of number from string like "90th percentile" or "percentile 90"
        import re
        match = re.search(r'(\d+)', prompt)
        if match:
            p = float(match.group(1))
            try:
                val = calculate_percentile(data, p)
                return f"The {p}th percentile is {val:.2f}."
            except (StatisticsError, ValueError) as e:
                return str(e)
        return "Please specify which percentile you want (e.g., '90th percentile')."

    # Help / Commands
    if any(word in prompt_low for word in ["help", "commands", "what can you do", "features"]):
        return (
            "I can calculate statistics for you. Try asking about:\n"
            "- Mean, Median, Mode\n"
            "- Standard Deviation, Variance, IQR\n"
            "- Percentiles (e.g. '90th percentile')\n"
            "- Quartiles\n"
            "- Count (e.g. 'how many 5?')\n"
            "- Size/Length\n"
            "- Summary/All Stats"
        )

    return "I'm not sure how to answer that yet. I understand questions about mean, median, mode, standard deviation, quartiles, and general summaries. Try typing 'help' to see what I can do."
