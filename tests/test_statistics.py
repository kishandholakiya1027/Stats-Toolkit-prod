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
    assert "total of 3 items" in process_prompt(data, "what is the lenth")
    assert "total of 3 items" in process_prompt(data, "count length")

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

def test_calculate_percentile_simple():
    from app.statistics import calculate_percentile
    data = [1, 2, 3, 4, 5]
    # 50th percentile should be median (3)
    assert calculate_percentile(data, 50) == 3.0
    # 0th percentile should be min (1)
    assert calculate_percentile(data, 0) == 1.0
    # 100th percentile should be max (5)
    assert calculate_percentile(data, 100) == 5.0

def test_calculate_percentile_interpolation():
    from app.statistics import calculate_percentile
    data = [15, 20, 35, 40, 50]
    # 40th percentile
    # n=5. index = (5-1)*0.4 = 1.6
    # lower=1 (20), upper=2 (35). fraction=0.6
    # 20 + 0.6*(35-20) = 20 + 9 = 29
    assert calculate_percentile(data, 40) == 29.0

def test_calculate_iqr():
    from app.statistics import calculate_iqr
    data = [1, 2, 3, 4, 5, 6, 7, 8]
    # n=8. 
    # Q1 (25%): idx = 7*0.25 = 1.75. 2 + 0.75*(3-2) = 2.75
    # Q3 (75%): idx = 7*0.75 = 5.25. 6 + 0.25*(7-6) = 6.25
    # IQR = 6.25 - 2.75 = 3.5
    assert calculate_iqr(data) == 3.5

def test_percentile_errors():
    from app.statistics import calculate_percentile, StatisticsError
    with pytest.raises(StatisticsError):
        calculate_percentile([], 50)
    with pytest.raises(ValueError):
        calculate_percentile([1, 2], 101)
    with pytest.raises(ValueError):
        calculate_percentile([1, 2], -1)

def test_process_prompt_percentile():
    from app.statistics import process_prompt
    data = [1, 2, 3, 4, 5]
    res = process_prompt(data, "what is the 50th percentile?")
    assert "50.0th percentile is 3.00" in res
    assert "Interquartile Range (IQR) is 2.00" in process_prompt(data, "calculate iqr")
    assert "The quartiles are" in process_prompt(data, "show quartiles")
