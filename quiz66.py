my_list = [21,25,21,23,22,20]
my_list.append(31)
my_list.extend([29,33,30])
num1 = my_list[0]
num2 = my_list[-1]
my_list.index(31)

print(num1)
print(num2)
print(my_list)

#append追加一个元素，[1,2,3]会追加列表
#extend将容器内数值一次取出，追加到列表尾部[1,2,3]会追加1,2,3,