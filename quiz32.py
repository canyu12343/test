if int(input("请输入第一次猜想的数字：")) == 10:
    print("第一次就对了")
elif int(input("不对，再猜一次：")) == 10:
    print("第二次就对了")
elif int(input("不对，再猜最后一次：")) == 10:
    print("第三次就对了")
else:
    print("我想的是10")