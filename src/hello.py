# name = input('请输入Name')

# print('hello world', name)

# a = """
#     123
#     123
#     3234234
#     """

# print(a)

# a = True
# b = False

# if a and b:
#   c = 2



# c = None
# d = 1
# f = 0.1
# g = 'No'
# h = {
#   a:'1'
# }
# g = ['1',2,3]

# f = b'\xe4\xb8\xad\xff'

# print(f.decode("utf-8",errors='ignore'))

# j = f'Hello world {d} {g}'

# q = (1,)
# s = (1,2,3,4)

# y = [1,2,3,4]

height = 1.75
weight = 80.5
BMI = weight / (height * height)
desc = ''
if BMI < 18.5:
  desc = '过轻'
elif BMI < 25:
  desc = '正常'
elif BMI < 28:
  desc = '过重'
elif BMI < 32:
  desc = '肥胖'
else:
  desc = '严重肥胖'


print('身高：%.2f, 体重：%.1f, BMI：%.2f, 属于%s' % (height,weight,BMI,desc))

