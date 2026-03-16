import pytest
from datetime import datetime
from seasons import calculate_minutes, convert_to_words

def test_invalid():
    assert calculate_minutes(datetime(2026, 2, 22, 0, 0, 0)) == 0


def test_words():
    assert convert_to_words(200) == "Two hundred"
    assert convert_to_words(22000) == "Twenty-two thousand,"
