import json
from  pyecharts.options import *
from  pyecharts.charts import Bar,Timeline
from pyecharts.globals import ThemeType

f  = open("D:/1960-2019全球GDP数据.csv","r",encoding="GB2312")
datalines = f.readlines()
f.close()
datalines.pop(0)
data_dict ={}
for line in datalines:
    year = int(line.split(",")[0])
    country = line.split(",")[1]
    GDP = float(line.split(",")[2])
    try:
        data_dict[year].append([country,GDP])
    except  KeyError:
        data_dict[year]=[]
        data_dict[year].append([country,GDP])

sorted_year_list = sorted(data_dict.keys())

timeline =Timeline({"theme" : ThemeType.LIGHT})

for year in sorted_year_list:
    data_dict[year].sort(key=lambda element:element[1],reverse=True)
    year_data = data_dict[year][0:8]
    x_data = []
    y_data = []
    for country_GDP in year_data:
        x_data.append(country_GDP[0])
        y_data.append(country_GDP[1])

    bar = Bar()
    x_data.reverse()
    y_data.reverse()
    bar.add_xaxis(x_data)
    bar.add_yaxis("GDP",y_data,label_opts=LabelOpts(position="right"))
    bar.reversal_axis()
    bar.set_global_opts(
        title_opts= TitleOpts(title = f"{year}年全国前八GDP数据")
    )


    timeline.add(bar,str(year))

timeline.add_schema(
    play_interval=1000,
    is_timeline_show=True,
    is_auto_play=True,
    is_loop_play=True
)

timeline.render(
    "1960-2019全国GDP前八test.html"
)

