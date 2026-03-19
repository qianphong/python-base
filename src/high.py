from functools import reduce


def normalize(name):
    return name.capitalize()
# 测试:
L1 = ['adam', 'LISA', 'barT']
L2 = list(map(normalize, L1))
print(L2)


def prod(L):
  
    return reduce(lambda a,b:a*b,L)

print('3 * 5 * 7 * 9 =', prod([3, 5, 7, 9]))
if prod([3, 5, 7, 9]) == 945:
    print('测试成功!')
else:
    print('测试失败!')


L = [('Bob', 75), ('Adam', 92), ('Bart', 66), ('Lisa', 88)]

def by_name(t):
    print(t)
    return t[1] * -1

L2 = sorted(L, key=by_name)
print(L2)

def inc():
    x = 0
    def fn():
        nonlocal x
        x = x + 1
        return x
    return fn

f = inc()
print(f())
print(f())

def createCounter():
    n = 0
    def counter():
        nonlocal n
        n = n + 1
        return n 
    return counter

# 测试:
counterA = createCounter()
print(counterA(), counterA(), counterA(), counterA(), counterA()) # 1 2 3 4 5
counterB = createCounter()
if [counterB(), counterB(), counterB(), counterB()] == [1, 2, 3, 4]:
    print('测试通过!')
else:
    print('测试失败!')


import functools
def wraps(func):
    def decorator(fu):
        fu.__name__ = func.__name__
        return fu
    return decorator
def log(func):
    @functools.wraps(func)
    def wrapper(*args,**kw):
        print('call %s():' % func.__name__)
        return func(*args,**kw)
    return wrapper


@log
def now1():
    print('2026-01-15')

f = now1

f()

print(f.__name__)
print(now1.__name__)


def partial(fn,**kw):
    def wrapper(*args, **kwargs):
        merged = {**kw, **kwargs} 
        return fn(*args,**merged)
    return wrapper

int2 = partial(int, base = 16)

print(int2('111',base = 2))
