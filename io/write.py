import time
n = 1
while n <= 10:
  timeStr = time.strftime('%Y-%m-%d %H:%M:%S', time.localtime())
  print(n, timeStr)
  with open('test.txt', 'a') as file:
    file.write(f'\n[{timeStr}]: {n}')
  time.sleep(0.1)
  n += 1


with open('test.txt','r') as file:
  print(file.readlines())


try:
  print(int('12'))
except ValueError as err:
  print(err)
except TypeError:
  print('type Error')
except:
  print('any error')
else:
  print('else try')
finally:
  print('finally')