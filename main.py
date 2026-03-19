#!/usr/bin/env python3
# -*- coding utf-8 -*-

'a test module'

__author__ = 'pq'

import sys
_a = 2
def test():
  args = sys.argv
  len_of_args = len(args)
  print(args, _a)
  match len_of_args:
    case 1:
      print('Hello world')
    case 2:
      print('Hello ,%s!' % args[1])
    case _:
      print('To many arguments!')
print(__name__)
if __name__ == '__main__':
  test()
 


