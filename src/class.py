from enum import Enum

class Student(object):
  def __init__(self, name, score = 0):
    self.__name = name
    self.__score = score
  def print_score(self):
    print('%s: %s' % (self.__name,self.__score))

  @property
  def age(self):
    return self._age
  
  @age.setter
  def age(self,age):
    if not isinstance(age,int):
      raise ValueError('age must be an interger!')
    if age < 0 or age >100:
      raise ValueError('age must between 0~100!')
    self._age = age

foo = Student('foo',90)
bar = Student('bar')
foo.age = 1

foo_print_score = getattr(foo,'print_score')
foo_print_score()

print(foo._Student__name, bar._Student__name, foo is bar)
foo.print_score()
bar.print_score()

class Animal(object):
  name = 'Animal'
  def run(self):
    print('%s is running...'% self.name)


class Dog(Animal):
  name = 'Dog'

class Cat(Animal):
  name = 'Cat'

qq = Cat()
qq.run()

print(isinstance(qq,Animal))

print(type(Cat) == type(Dog))
print(dir(qq))
print(hasattr(qq,'run'))



class Screen(object):
  __slots__ = ('width','height')
  @property
  def resolution(self):
    return self.width * self.height

s = Screen()

s.width = 1024
s.height = 768
print('resolution = ', s.resolution)

if s.resolution == 786432:
    print('测试通过!')
else:
    print('测试失败!')


Month = Enum('Month',('Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'))

for name, member in Month.__members__.items():
  print(name,member.value)