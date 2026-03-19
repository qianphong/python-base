from datetime import datetime,timedelta

t = datetime.now()
t = t + timedelta(seconds=3600)
print(t.__str__())
print(t.strftime('%Y-%m-%d %H:%M:%S'))

import time
t2 = time.time()
print(time.strftime('%Y-%m-%d %H:%M:%S',time.localtime(t2)))


def merge(obj1, obj2):
  for key in obj2:
    obj1[key] = obj2[key]
  return obj1

print(merge({'a':1,'b':2},{'c':3,'d':4}))

for i in enumerate({'a':1,'b':2,'c':3}):
  print(i)
