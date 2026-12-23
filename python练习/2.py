#!/usr/bin/python
# -*- coding: UTF-8 -*-

d = {}
d['one'] = "This is one"
d[2] = "This is two"

tinydict = {'name': 'runoob','code':6734, 'dept': 'sales'}


print(d['one'])          # 输出键为'one' 的值
print(d[2])              # 输出键为 2 的值
print(tinydict)          # 输出完整的字典
print(list(tinydict.keys()))      # 输出所有键
print(list(tinydict.values()))    # 输出所有值


letter =0
i=0
while (letter<3):
    if letter == 2:
        pass
        print('xxx')
    else:
        print(1)
    letter += 1