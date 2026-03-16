import pytest
from jar import Jar


def test_init():
    with pytest.raises(ValueError):
        Jar(-12)


def test_str():
    jar = Jar()
    assert str(jar) == ""
    jar.deposit(1)
    assert str(jar) == "🍪"
    jar.deposit(11)
    assert str(jar) == "🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪"


def test_deposit():
    jar = Jar()
    jar.deposit(0)
    assert str(jar) == ""
    jar.deposit(12)
    assert str(jar) == "🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪"
    with pytest.raises(ValueError):
        jar.deposit(13)
    with pytest.raises(ValueError):
        jar.deposit(-1)



def test_withdraw():
    jar = Jar()
    jar.deposit(4)
    jar.withdraw(2)
    assert str(jar) == "🍪🍪"
    with pytest.raises(ValueError):
        jar.withdraw(4)
