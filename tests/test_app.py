from app import add,positive
def test_add():
  assert add(2,3) == 5
def test_positive():
  assert positive(5) is True
def test_not_pos(): assert positive(-1) is False
