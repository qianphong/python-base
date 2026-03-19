def f1(name,/,age,*args,):
  print('name:%s,age:%.2f' % (name,age))

f1('a',2)

f1('a', age=2)

def f2(a=1,*args,b):
  pass

f2(3,2,3,b=2)

