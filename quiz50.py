money = 10000
for i in range(1,21):
    import  random
    score = random.randint(1,10)
    if score < 5:
        print(f"员工{i}绩效分{score}，不满足，下一位")
        continue
    if money >= 1000:
        money -= 1000
        print(f"员工{i}，满足条件发工资1000，公司余额{money}")
    else:
        print(f"余额不足，下个月再发")
        break
