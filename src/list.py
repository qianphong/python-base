import types

# list
classmates = ['Michael', 'Michael', 'Bob', 'Func']
first = classmates[0]
classmate_lenght = len(classmates)
classmates.append('My')
classmates.insert(1, 'Yes')
print(classmates.pop())
print(classmates.count('Michael'))
print(classmates, classmates.__len__())

# tuple
ages = (1, 2, 3)
questions = () # 空的tuple
answers = (1,) # 单个元素
print((1))
print(answers)

names = ['a', 'b', 'c']
for name in names:
  print(name)

counts = range(101)
sum = 0
for i in counts:
  sum += i

print(sum)


sum2 = 0
n = 10
while n > 0:
  sum2 += n
  if sum2 > 30:
    break
  n = n - 1
  print(sum2, n)

print(sum2)

print(isinstance(types.LambdaType, types.FunctionType))