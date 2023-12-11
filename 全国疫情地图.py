import json
from pyecharts.charts import Map
from pyecharts.options import TitleOpts,VisualMapOpts
f = open("D:/疫情.txt","r",encoding="UTF-8")
data = f.read()
data_dict = json.loads(data)
province = data_dict["areaTree"][0]["children"]
data_list =[]
for i in province:
    name = i["name"]+"省"
    confirm = i["total"]["confirm"]
    data_list.append((name,confirm))

map =   Map()
map.add("各省份确诊人数",data_list,"china")
map.set_global_opts(
    title_opts= TitleOpts(title = "全国疫情地图"),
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
map.render("全国疫情地图.html")

