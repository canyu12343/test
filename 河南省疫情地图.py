import json
from pyecharts.charts import Map
from pyecharts.options import *

f = open("d:/疫情.txt","r",encoding="UTF-8")
data =f.read()
f.close()
data_dict = json.loads(data)
data_list = []
city_datas = data_dict["areaTree"][0]["children"][3]["children"]
for datas in city_datas:
    name = datas["name"]+"市"
    confirm = datas["total"]["confirm"]
    data_list.append((name,confirm))
data_list.append(("济源市",5))

map = Map()
map.add("河南省疫情分布",data_list,"河南")
map.set_global_opts(
    title_opts= TitleOpts(title = "河南省疫情地图"),
    visualmap_opts= VisualMapOpts(
        is_show=True,
        is_piecewise=True,
        pieces=[
            {"min":1,"max":99,"label":"1-99人","color":"#CCFFFF"},
            {"min":100,"max":999,"label":"1-99人","color":"#FFFF99"},
            {"min":1000,"max":4999,"label":"1-99人","color":"#FF9966"},
            {"min":5000,"max":9999,"label":"1-99人","color":"#FF6666"},
            {"min":10000,"max":99999,"label":"1-99人","color":"#CC3333"},
            {"min":100000,"label":"1-99人","color":"#996633"}
        ]
    )
)
map.render("河南省疫情地图.html")