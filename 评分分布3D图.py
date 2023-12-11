#导入模块
from pyecharts.charts import Bar3D
from pyecharts.options import *
#导入x轴数据
x_data =["河西食堂",
    "河东食堂",
    "丽娃食堂",
    "田家炳教学楼",
    "共青场",
    "丽娃操场",
    "夏雨岛",
    "篮球场",
    "图书馆"
]
#导入y轴数据
bar3d = Bar3D()
y_data = [
    "一分",
    "二分",
    "三分",
    "四分",
    "五分",
    ]
#导入各数据的坐标，第一个是x轴，第二个是y轴，第三个是z轴
data = [
    [0, 0, 4.55], [0, 1, 4.55], [0, 2, 29.55], [0, 3, 34.09], [0, 4, 27.27],

    [1, 0, 6.82], [1, 1,11.36], [1, 2, 29.55], [1, 3, 29.55], [1, 4, 22.73],

    [2, 0, 4.55], [2, 1, 6.82], [2, 2,43.18], [2, 3, 25], [2, 4, 20.45],

    [3, 0, 4.55], [3, 1, 4.55], [3, 2, 20.45], [3, 3, 54.55], [3, 4, 15.91],

    [4, 0, 6.82], [4, 1, 20.45], [4, 2, 25], [4, 3, 27.27], [4, 4, 20.45],

    [5, 0, 9.09], [5, 1, 20.45], [5, 2, 25], [5, 3, 25], [5, 4, 20.45],

    [6, 0, 4.55], [6, 1, 6.82], [6, 2, 25], [6, 3, 31.82], [6, 4, 31.82],

    [7, 0, 6.82], [7, 1, 20.45], [7, 2, 27.27], [7, 3, 25], [7 , 4, 20.45],

    [8, 0, 6.82], [8, 1, 4.55], [8, 2,25], [8, 3, 15.91], [8 , 4, 47.73],

    ]
#制作整体
bar3d = Bar3D()

    # 数据导入主题
bar3d.add(
        series_name="", # 设置序列名称
        data=[[d[0], d[1], d[2]] for d in data],# 将data元素封装成以列表为元素的列表，数据不变
        # 设置x,y,z轴的内容并设置标签的相关属性
        xaxis3d_opts=Axis3DOpts(data=x_data, type_="category", name='地点', is_show=True, axislabel_opts=LabelOpts(rotate=30, interval=0)),
        yaxis3d_opts=Axis3DOpts(data=y_data, type_="category", name='评分'),
        zaxis3d_opts=Axis3DOpts(type_="value", name='占比')
        )
 # 设置全局变量
bar3d.set_global_opts(
        # 颜色设置
        visualmap_opts=VisualMapOpts(
            #设置最大值，百分制，为100
            max_=100,
            #设置颜色变化序列从蓝到红
            range_color=
                ["#313695",
                "#4575b4",
                "#74add1",
                "#abd9e9",
                "#e0f3f8",
                "#ffffbf",
                "#fee090",
                "#fdae61",
                "#f46d43",
                "#d73027",
                "#a50026"
                ]
        ),
    # 设置总标题
    title_opts=TitleOpts(title="3D评分分布",pos_bottom="1%",pos_right="center")  ,
    #控制图例
    legend_opts=LegendOpts(is_show=True),
    # 工具操作模块
    toolbox_opts=ToolboxOpts(is_show=True),
    )
#命名导出
bar3d.render("3D评分分布.html")