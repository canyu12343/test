fr =  open('D:/bill.txt','r',encoding = 'UTF-8')
for i in fr:
    print(i)
    t = i.strip() .split(',')[4]
    if t == '正式':
        fa = open('D:/bill2.txt', 'a', encoding='UTF-8')
        fa.write(i)
        fa.close()

fr =  open('D:/bill.txt','r',encoding = 'UTF-8')
fw = open('D:/bill2.txt', 'w', encoding='UTF-8')
for i in fr:
    line = line.strip()
    if line.slplit(',')[4] == '测试':
        fw.write(line)
        fw.write('\n')
fr.close()
fw.close()