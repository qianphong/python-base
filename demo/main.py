# a = float(input('输入三角形第一边长'))
# b = float(input('输入三角形第二边长'))
# c = float(input('输入三角形第三边长'))

# s = (a + b + c) / 2

# area = (s * (s - a) * (s - b) * (s - c)) ** 0.5

# print('三角形面积为 %.2f' % area)


class EBook:
  def __init__(self, title, author, pages):
    self.title = title
    self.author = author
    self.pages = pages
    self.__current_page = 1

  def next_page(self):
    if self.page < self.pages:
      self.page += 1
      print(f'当前是{self.page}页')
    else:
      print('已经是最后一页了')

  @property
  def page(self):
    return self.__current_page
  
  @page.setter
  def page(self, value):
    if value < 0 or value > self.pages:
      raise ValueError('超出范围')
    else:
      self.__current_page = value
  
  def get_current_page_content(self):
    return f"Page {self.page} of {self.pages}"

  def __str__(self):
    return f"{self.title} by {self.author}, {self.pages} pages"
  
# a = EBook('钢铁是怎样炼成的',author="保尔柯察金",pages=10)

# print(a)
# while a.page < a.pages:
#   a.next_page()

# a.page = 12

c = 1
d = 2
print(c,d)
c,d = d,c
print(c,d)
