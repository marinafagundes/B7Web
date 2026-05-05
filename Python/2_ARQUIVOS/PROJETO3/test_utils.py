from utils import say_hi, sum

def test_say_hi():
    assert say_hi("Bonieky") == "Opa, tudo bem? Eu sou Bonieky"

def test_sum_normal():
    assert sum(10,5) == 15

def test_sum_equal():
    assert sum(1,1) == 2

def test_sum_negative():
    assert sum(-5,5) == 0