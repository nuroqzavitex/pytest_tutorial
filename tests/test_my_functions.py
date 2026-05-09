import pytest
import time
import source.my_functions as my_functions

def test_add():
  results = my_functions.add(1, 4)
  assert results == 5

def test_add_string():
  results = my_functions.add("i like ", "burgers")
  assert results == "i like burgers"

def test_divide():
  results = my_functions.divide(10, 5)
  assert results == 2

def test_divide_by_zero():
  with pytest.raises(ValueError):
    my_functions.divide(10, 0)

@pytest.mark.slow
def test_very_slow():
  time.sleep(5)
  results = my_functions.divide(10, 2)
  assert results == 5

@pytest.mark.skip(reason="This feature is currently broken")
def test_add():
  assert my_functions.add(1, 2) == 3

@pytest.mark.xfail(reason='We know we cannot divide by zero')
def test_divide_zero_broken():
  my_functions.divide(10, 0)