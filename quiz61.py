money = 5000000
name = None
name = input("请输入你的姓名")
def query(show_header):
    if show_header:
        print("------------查询余额--------------")
    print(f"{name},你好，你的余额剩余{money}元")
def save(num):
    global money
    money +=num
    print("------------存款--------------")
    print(f"{name},你好，你的存款{money}元成功")
    query(False)

def get_money(num):
    global money
    money-= num
    print("------------取款--------------")
    print(f"{name},你好，你的取款{num}元成功")
    query(False)

def main():
    print("-----------主菜单--------------")
    print(f"{name},你好，欢迎来到ATM")
    print("查询余额\t[输入1]")
    print("存款\t[输入2]")
    print("退款\t[输入3]")
    print("退出\t[输入4]")
    return input("请输入你的选择")
while True:
    key_input = main()
    if key_input == "1":
        query(True)
        continue
    if key_input == "2":
        num = int(input("请输入你想存的钱"))
        save(num)
        continue
    if key_input == "3":
        num = int(input("请输入你想存的钱"))
        get_money(num)
        continue
    else:
        print("程序退出")
        break