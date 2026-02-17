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

def test_calculate_mode_tuple():
    assert calculate_mode((1, 1, 2)) == [1]
