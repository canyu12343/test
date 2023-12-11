#答案
i = 1
while i <= 9:
    j = 1
    while j<= i:
       print(f"{j}*{i}={j*i}\t",end="")
       j += 1

    i +=1
    print()#输出空为了换行

#自解
i = 0
while i< 10:
    i += 1
    j = 1
    print()
    while j <= i:
      print(f"{i}*{j}={i * j}\t", end="" )
      j += 1