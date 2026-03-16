import pytest

from numb3rs import validate

def test_range():
    assert validate("123.1212.12.12") == False
    assert validate("266.12.12.0") == False
    assert validate("cat") == False
    assert validate("255.255.255.255") == True
    assert validate("0.0.0.0") == True
    assert validate("12.123.0.4") == True

def test_bytes():

    assert validate("12.12.12.12") == True
    assert validate("234.123.12.0.1") == False

