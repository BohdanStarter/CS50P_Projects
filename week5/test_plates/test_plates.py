import pytest
from plates import is_valid

def test_alpha():
    assert is_valid("ABC123") == True
    assert is_valid("A2AB") == False
    assert is_valid("12ABC") == False
    assert is_valid("2AA") == False
    assert is_valid("AAA34A") == False
    assert is_valid(" ") == False
    assert is_valid("AA123") == True

def test_number():
    assert is_valid("HE34YU") == False

def test_lenth():
    assert is_valid("A1") == False
    assert is_valid("HELLOALL") == False

def test_zero():
    assert is_valid("HE02") == False
    assert is_valid("HE20") == True

def test_others():
    assert is_valid("Hello?") == False
