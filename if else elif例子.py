age = int(input("请输入你的年龄"))
rank= int(input("请输入你的等级"))
year= int(input("请输入你的工龄"))
if age >= 18:
    print("年龄大于等于18")
    if age < 30:
      print("年龄小于30")
      if year > 2:
          print("年龄大于18，小于30，工龄二以上，欢迎领取礼物")
      else:
          print("你的年限不够不能领取")
    elif rank > 3:
      print("成年，等级三以上，欢迎领取礼物")
    else:
      print("等级不够不能领取")
else:
    print("未成年不能领取")