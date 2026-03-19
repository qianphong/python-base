# dict
ages = {'A': 1,'B': 2}
print(ages['A'])

for age in ages:
  print(age, ages[age])

ages['C'] = 3

print(ages.get('D'))

ages.pop('B')

print(ages)

# set

values = {1,2,3,'a',3}

values.add(1)
print(values)

items = set(range(10))
print(items)

print(values & items)
print(values | items)
