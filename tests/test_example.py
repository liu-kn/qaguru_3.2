import pytest

@pytest.mark.first
def test_first():
    assert 1+2==3

def test_second():
    assert True

def test_third():
    pass

def test_fourth():
    value = 1+2
    print(value)
    assert value == 2

def test_fifth():
    assert 'hello' == 'hi'

def test_sixth():
    assert 'hello' == 'world'

def test_seventh():
    assert 'hello' in ('hello, world')

def test_eighth():
    assert len ('hello') == 5

