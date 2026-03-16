from fuel import convert, gauge
import pytest

def test_convert():
    assert convert("0/10") == 0
    assert convert("1/4") == 25
    assert convert("99/100") == 99

def test_value():
    with pytest.raises(ValueError):
        convert("12/10")
    with pytest.raises(ValueError):
        convert("-9/10")
    with pytest.raises(ValueError):
        convert("9/-10")
    with pytest.raises(ValueError):
        convert("-10/-9")
    with pytest.raises(ValueError):
        convert("cat/dog")

def test_zero():
    with pytest.raises(ZeroDivisionError):
        convert("1/0")
def test_gauge():
    assert gauge(1) == "E"
    assert gauge(99) == "F"
    assert gauge(35) == "35%"
