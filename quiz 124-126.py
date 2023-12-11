import json
from pyecharts.charts import Bar
from pyecharts.options import *
from pyecharts.globals import ThemeType

record_list1 =[]
f = open("D:/2011年1月销售数据.txt","r",encoding="UTF-8")
for line in f.readlines():
    data_list = line.strip().split(",")
    record = (data_list[0],data_list[1],int(data_list[2]),data_list[3])
    record_list1.append(record)
f.close()

f = open("D:/2011年2月销售数据JSON.txt", "r", encoding="UTF-8")
record_list2 = []
for line in f.readlines():
    data_dict = json.loads(line)
    record = (data_dict["date"], data_dict["order_id"], int(data_dict["money"]), data_dict["province"])
    record_list2.append(record)
f.close()

all_data = record_list1 + record_list2

data_dict ={}
for record in all_data:
    if record[0] in data_dict.keys():
        data_dict[record[0]] +=record[2]
    else:
        data_dict[record[0]] =record[2]
bar = Bar(init_opts=InitOpts(theme=ThemeType.LIGHT))

bar.add_xaxis(list(data_dict.keys()))
bar.add_yaxis("消费额",list(data_dict.values()),label_opts=LabelOpts(is_show=False))
bar.set_global_opts(
    title_opts=TitleOpts(title = "每日销售额")
)

bar.render("每日销售额test.html")