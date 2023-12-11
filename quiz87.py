f = open('D:/test.txt ','r',encoding='UTF-8')
#content = f.read()
#num = content.count('itheima')
#print(num)

count =0
for line in f:
    words = line.split(' ')
    print(words)
    for word in words:
        print(word)
        if word == 'itheima':
            count +=1
print(count)