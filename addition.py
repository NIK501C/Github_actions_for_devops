def add(a, b):
    return a + b

def test_add():
    assert add(1,2) == 3
    assert add(7,5) == 12
    assert add(1, -1) == 0