# from "/workspace/110671958/test_twttr/twttr" import shorten
from twttr import shorten
import pytest

def test_int():
    with pytest.raises(TypeError):
        shorten(1)
    assert shorten("123") == "123"

def test_lower():
    assert shorten("Hello World") == "Hll Wrld"

def test_upper():
    assert shorten("OMG HELLO MAN") == "MG HLL MN"

def test_novowels():
    assert shorten("Hll Hw r ?") == "Hll Hw r ?"

