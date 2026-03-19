import time

# for i in range(101): # 添加进度条图形和百分比
#     n = i // 2
#     bar = '[' + '=' * n + ' ' * (50 - n) + ']'
#     print(f"\r{bar} {i:3}%", end='', flush=True)
#     time.sleep(0.05)
# print()

# print('1'.__add__('1'))

# print('a' not in 'abc')
# a = 'a'
# print(str('a') is a)

# print(f'{1+1=}')
# print([x for x in range(10)])
# print({x:x*x for x in range(10) if x % 2 == 0})
# print({x for x in 'abc'} in {x for x in 'abcdef'}  )
# n = 1
# while n <= 40:
#   n += 1
#   print(f'{n=}',end=',')
#   time.sleep(0.05)
# print(' ')
import sys

ls = (1,4,2)
it = iter(ls)
# print(next(it))
# print(next(it))
# print(next(it))

# while True:
#   try:
#     print(next(it))
#   except StopIteration:
#     sys.exit()

# class A:
#   def __iter__(self):
#     self.a = 1
#     return self
  
#   def __next__(self):
#     if self.a <= 20:
#       x = self.a
#       self.a += 1
#       return x
#     else:
#       raise StopIteration
  
# myClass = A()
# myIter = iter(myClass)

# for x in myIter:
#   print(x)
#   time.sleep(0.1)
    

# def countdonw(n):
#   while n > 0:
#     print('before yield')
#     yield n
#     print('after yield')
#     n -= 1

# generator = countdonw(5)

# print(next(generator))
# print(next(generator))
# print(next(generator))
# print(next(generator))


def fibonacci(n):
  a,b,counter = 0,1,0
  while True:
    if(counter > n):
      return 
    yield a
    a,b = b,a+b
    counter+=1

f = fibonacci(10)

while True:
  try:
    print(next(f),end=' ')
  except StopIteration:
    sys.exit()

def fibonacci(n):
  a,b,counter = 0,1,0

  while counter <= n:
    # print(a,end=' ')
    yield a
    a,b = b,a+b
    counter += 1


n = fibonacci(10)

for i in n:
  print(i,end=' ')
