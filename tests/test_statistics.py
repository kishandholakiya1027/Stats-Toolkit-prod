import pytest
from app.statistics import calculate_mode, StatisticsError

def test_calculate_mode_single():
    assert calculate_mode([1, 2, 2, 3]) == [2]

def test_calculate_mode_multiple():
    # Sort for comparison as dictionary order might vary (though stable in 3.7+)
    result = calculate_mode([1, 1, 2, 2, 3])
    assert sorted(result) == [1, 2]

def test_calculate_mode_all_unique():
    result = calculate_mode([1, 2, 3])
    assert sorted(result) == [1, 2, 3]

def test_calculate_mode_strings():
    assert calculate_mode(["apple", "banana", "apple"]) == ["apple"]

def test_calculate_mode_empty_list():
    with pytest.raises(StatisticsError, match="empty dataset"):
        calculate_mode([])

def test_calculate_mode_invalid_type():
    with pytest.raises(TypeError, match="list or tuple"):
        calculate_mode(123)

def test_calculate_tuple():
    assert calculate_mode((1, 1, 2)) == [1]

def test_process_prompt_mode():
    from app.statistics import process_prompt
    data = [1, 2, 2, 3]
    assert "most frequent item is '2'" in process_prompt(data, "What is the mode?")
    assert "appearing 2 times" in process_prompt(data, "popular")

def test_process_prompt_count():
    from app.statistics import process_prompt
    data = ["A", "A", "B"]
    assert "value 'A' appears 2 times" in process_prompt(data, "how many A?")
    assert "value 'B' appears 1 times" in process_prompt(data, "count for B")

def test_process_prompt_unique():
    from app.statistics import process_prompt
    data = [1, 2, 3, 3]
    assert "3 unique items" in process_prompt(data, "How many distinct items?")

def test_process_prompt_size():
    from app.statistics import process_prompt
    data = [1, 2, 3]
    assert "total of 3 items" in process_prompt(data, "What is the size?")

def test_process_prompt_empty():
    from app.statistics import process_prompt
    assert "dataset is empty" in process_prompt([], "mode?")

def test_calculate_mean():
    from app.statistics import calculate_mean
    assert calculate_mean([1, 2, 3]) == 2.0

def test_calculate_mean_non_numeric():
    from app.statistics import calculate_mean
    with pytest.raises(StatisticsError, match="non-numeric"):
        calculate_mean(["a", "b"])

def test_calculate_median():
    from app.statistics import calculate_median
    assert calculate_median([1, 3, 2]) == 2.0
    assert calculate_median([1, 2, 3, 4]) == 2.5

def test_calculate_variance():
    from app.statistics import calculate_variance
    assert calculate_variance([1, 2, 3]) == 1.0

def test_calculate_std_dev():
    from app.statistics import calculate_std_dev
    assert calculate_std_dev([1, 2, 3]) == 1.0

def test_process_prompt_extended():
    from app.statistics import process_prompt
    data = [1, 2, 3]
    assert "mean (average) is 2.00" in process_prompt(data, "What is the average?")
    assert "median value is 2.00" in process_prompt(data, "median")
    assert "standard deviation is 1.0000" in process_prompt(data, "std dev")
    assert "Summary" in process_prompt(data, "give me a summary")
