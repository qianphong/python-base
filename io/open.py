# import types

# f = open('test.txt', 'r')

# try:
#   content = f.read()
#   print(content.encode('ASCII'))
# finally:
#   f.close()

# with open('test.txt','r') as file:
#   content = file.read()
#   print(content.encode('utf-8').hex())
# t = f.read()
# print(f)

# f.close()

# fn = lambda x:{'name':x['name'],'age':x['age']}

# print(fn({'name':1,'age':12,'score':'100'}))

# print(isinstance(fn, types.LambdaType))
import time

class test():
  def __init__(self,value):
    print('__init__')
    self.value = value

  def __enter__(self):
    self.start = time.time()
    print('enter test')
    return self

  def __exit__(self,exc_type,exc_value,ext_tb):
    self.end = time.time()
    print('exit test',exc_type,exc_value,ext_tb)
    print(f'耗时:{self.end - self.start:.2f}s')
    return False


with test(1) as a:
  sum(range(1000000))
  print(a.value)


import contextlib

@contextlib.contextmanager
def tag(name):
  start = time.time()
  print('start:%f' % start)
  yield name
  end = time.time()
  print(f"used:{end - start:.2f}s")

with tag('Hello') as text:
  print(text, sum(range(1000000)))


class MyRange:
  def __init__(self, count):
    self.count = count

  def __iter__(self):
    self.a = 0
    return self
  
  def __next__(self):
    if self.a < self.count:
      self.a += 1
      return self.a
    else:
      raise StopIteration

def repeat(n = 1):
  def decorator(func):
    def wrapper(*args, **kwargs):
      for i in iter(MyRange(n)):
        print(i, end=' ')
        func(*args,**kwargs)
    return wrapper
  return decorator

@repeat(3)
def printA():
  print('a')

printA()

import sys

print(dir())

if __name__ == '__main__':
  print('In Main')