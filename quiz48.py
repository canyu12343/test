i = 0
j = 0
for i in range(1,10):
    print()
    for j in range(1,i+1):
        print(f"{j}*{i}={i * j}\t",end="")
        j += 1
