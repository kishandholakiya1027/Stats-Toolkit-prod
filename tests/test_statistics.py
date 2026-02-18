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
