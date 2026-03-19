import math

h = '你好'.encode('utf-8')

hexStr = ''

strs = []

for i in h:
  strs.append(format(i,'08b'))


print(strs)
print(h)



def getAbs(x):
  if x >= 0:
    return x
  else:
    return -x
  
print(getAbs(-1))

def toDo():
  pass

if strs.__len__() > 3:
  pass

# 多个返回值

def move(x,y,step,angel=0):
  nx = x + step * math.cos(angel)
  ny = y - step * math.sin(angel)
  return (nx, ny)

x = move(100,100,60,math.pi / 6)

print(x[0]) 

# def quadratic(a, b, c):
#   return (-b + math.sqrt(b * 2 - 4 * a * c)) / (2 * a),  (-b - math.sqrt(b * 2 - 4 * a * c)) / (2 * a),

# print(quadratic(1, 3, -4))

def power(a, n = 2):
  s = 1
  while n > 0:
    n = n - 1
    s *= a
  return s

print(power(5, 3))

# 默认参数必须是不可变的

def push_end(ls = []):
  ls.append('end')
  print(ls)

print(push_end())
print(push_end([1]))
print(push_end())

# 可变参数，参数数量不确定

def calc(*numbers):
  sum = 0
  for n in numbers:
    sum += n * n
  return sum

print(calc(1,2,3,3))


# 可变关键字参数

def person(name, age, **kw):
  print('name:', name, 'age:', age, 'other:', kw)

person('Qian', 30, a=1, b=2)
c = {'a': 1, 'b': 2}
person('Peng', 30, **c)

# 命名关键字参数

def person3(name, age, *args, city, job):
    print('name:', name, 'age:', age, 'city:', city, 'job:', job, 'other:', args)

person3('Jack', 24, '123',345, city = 'changzhou', job = 'developer', )

# 参数组合

def f1(a,b,c=0,*args,**kw):
  print('a=',a,'b=',b,'c=',c,'args=',args,'kw=',kw)

f1(1,2)
f1(1,2,c=3)
f1(1,2,3,'a','b')
f1(1,2,3,'a','b',x=99)

def f2(a,b,c=0,*,d,f,**kw):
  print('a=',a,'b=',b,'c=',c,'d=',d,'f=',f,'kw=',kw)
f2(1, 2,f=12,d=99, ext=None)


# 递归函数

def fact(n, res = 1):
  if n == 1:
    return res
  return fact(n - 1, n * res)


print(fact(5))

# def move(n, a, b, c):
#     if n == 1:
#         print(a, '-->', c)

# # 期待输出:
# # A --> C
# # A --> B
# # C --> B
# # A --> C
# # B --> A
# # B --> C
# # A --> C
# move(3, 'A', 'B', 'C')

def hanoi(n, a, b, c):
    if n == 1:
        print(a, '-->', c)
    else:
        hanoi(n - 1, a, c, b)
        print(a, '-->', c)
        hanoi(n - 1, b, a, c)
# 调用
hanoi(3, 'A', 'B', 'C')