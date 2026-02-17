from collections import Counter
from typing import List, Any, Union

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
