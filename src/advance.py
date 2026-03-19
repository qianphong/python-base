# L = ['1', '2', '3', '4', '5', '6', '7', '8', '9']


# print(L[-3:-1])
# print(L[0:3:2])
# print(L[:])

# D =  ['1', '2', '3', '4', '5', '6', '7', '8', '9']


# def trim2(s):
#   return trimStart(s)

# def trimStart(s):
#   if s=='':
#      return s
#   if s[0]==' ':
#     return trimStart(s[1:])
#   else:
#     return trimEnd(s)
  
# def trimEnd(s):
#   if s=='':
#      return s
#   if s[-1]==' ':
#     return trimEnd(s[:-1])
#   else:
#     return s
  
# def trim(s):
#   while s[:1] == ' ':
#     s = s[1:]
#   while s[-1:] == ' ':
#     s = s[:-1]
#   return s
   

# if trim('hello  ') != 'hello':
#     print('测试失败!')
# elif trim('  hello') != 'hello':
#     print('测试失败!')
# elif trim('  hello  ') != 'hello':
#     print('测试失败!')
# elif trim('  hello  world  ') != 'hello  world':
#     print('测试失败!')
# elif trim('') != '':
#     print('测试失败!')
# elif trim('    ') != '':
#     print('测试失败!')
# else:
#     print('测试成功!')


def sort(ls):
    if len(ls) <= 1:
      return ls
    for i, value in enumerate(ls):
        if(i != 0):
            if(value < ls[i-1]):
                ls[i] = ls[i-1]
                ls[i-1] = value

    return [*sort(ls[:-1]) , ls[-1]]

print(sort([1,3,22,12,4]))

def findMinAndMax(L):
    if len(L) == 0:
        return None,None
    min = max = L[0]
    for v in L:
        if max < v:
            max = v
        if min > v:
            min = v
    return min,max
    # sorted = sort(L)
    # return (sorted[1], sorted[-1])

# 测试
if findMinAndMax([]) != (None, None):
    print('测试失败!')
elif findMinAndMax([7]) != (7, 7):
    print('测试失败!')
elif findMinAndMax([7, 1]) != (1, 7):
    print('测试失败!')
elif findMinAndMax([7, 1, 3, 9, 5]) != (1, 9):
    print('测试失败!')
else:
    print('测试成功!')


print([f'{x} * {y} = {x * y}' for x in range(1,11) for y in reversed(range(1,11))])

L1 = ['Hello', 'World', 18, 'Apple', None]
L2 = [x.lower() for x in L1 if isinstance(x, str)]

# 测试:
print(L2)
if L2 == ['hello', 'world', 'apple']:
    print('测试通过!')
else:
    print('测试失败!')


# 生成器

f = (x for x in range(1,10) if x % 2 == 0)

print(next(f))
print(next(f))
print(next(f))
print(next(f))

def fib(max):
    n,a,b = 0,0,1
    while n < max:
        print(b)
        a,b = b,a+b
        n += 1
    return 'done'

fib(10)