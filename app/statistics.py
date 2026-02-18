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
    if any(word in prompt_low for word in ["size", "total items", "total count", "many items"]):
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

    return "I'm not sure how to answer that yet. I currently understand questions about modes, counts, and dataset size."
