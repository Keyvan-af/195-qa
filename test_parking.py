from parking import *

def test_parking_fee_195():
    assert parking_fee(4) == 10 # normal
    assert parking_fee(2) == 0 # boundry
    assert parking_fee(3) == 5 # normal
    assert parking_fee(6) == 20 # normal
    assert parking_fee(7) == 25 # boundry
    assert parking_fee(8) == 25 # noraml
    assert parking_fee(0) == 0 # special

def test_is_valid_code_195():
    assert is_valid_code("12345678") is False 
    assert is_valid_code("123456789") is True
    assert is_valid_code("123456789abcd") is True
    assert is_valid_code("123456789abcde") is False
    assert is_valid_code("") is False
    assert is_valid_code(" ") is False

