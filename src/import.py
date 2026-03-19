# from func import getAbs

# print(getAbs(1))

print(''.join(['a', 'b', 'c']))

set1 = {1,2,3,'4'}

set2 = set('abcd5')
set3 = set('cdef85')
print(set3 - set2)
print(set2 | set3)
print(set2 & set3)
print(set2 ^ set3)

print((set2 - set3) | (set3 - set2))

print(True != False)
print(not True == False)
a = {'a':1}
b = dict([('a',1)])
print(a == b)
print(1 in set1)

def labui(n,a,b,c):
  if n == 1:
    print('%s -> %s' % (a, c))
  else:
    labui(n - 1, a, c, b)
    print('%s -> %s' % (a, c))
    labui(n - 1, b, a, c)


labui(3,'A','B','C')