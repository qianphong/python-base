

class B:
  def __init__(self, value: int):
    self.value  = value
  def __add__(self, other:int):
    return self.value + other
  def __radd__(self, other:int):
    return self.value + other

a = 1
b = B(2)

print(a + b)

from typing import List, Dict, Optional

c:List[int] = [1, 2]
d = [1]
e = {'a':1, 'B':2}
f:Dict[str, int] = {}

f['b'] = '2'

d:Optional[str]
