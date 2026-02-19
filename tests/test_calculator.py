from src.calculator import add

def test_add_fail():
    # This will fail because add(2, 3) returns -1 (2-3) instead of 5
    assert add(2, 3) == 5
