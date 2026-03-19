
'A module'

__author__ = 'pq'

count = 1

print('_count:%s' % count)

def add(n):
  global count
  count = count + n
  print(count)


def _private_1(name):
  return 'Hello, %s' % name

def _private_2(name):
  return 'Hi %s' % name

def gretting(name):
  if len(name) > 3:
    return _private_1(name)
  else:
    return _private_2(name)
  
