import random
num = random.randint(1,10)
num1 = int(input())
if num1 != num:
    print()
    if num1 > num:
        print("猜大了")
    elif num1 < num:
        print("猜小了")
else:
    print("猜对了")

num1 = int(input())
if num1 != num:
    print()
    if num1 > num:
        print("猜大了")
    elif num1 < num:
        print("猜小了")
else:
    print("第二次猜对了")

num1 = int(input())
if num1 != num:
    print()
    if num1 > num:
        print("猜大了")
    elif num1 < num:
        print("猜小了")
else:
    print("第三次猜对了")