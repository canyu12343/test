#导入模块
from pyecharts.charts import Bar
from pyecharts.options import *
#建立柱状图
bar = Bar()
#导入x轴参数
bar.add_xaxis(["河西食堂",
    "河东食堂",
    "丽娃食堂",
    "田家炳教学楼",
    "共青场",
    "丽娃操场",
    "夏雨岛",
    "篮球场",
    "图书馆"
])
#导入y轴分数
bar.add_yaxis(
    "ECNUer评分",[
        "3.75",
        "3.5",
        "3.5",
        "3.73",
        "3.34",
        "3.27",
        "3.8",
        "3.32",
        "3.93"
    ]
)
#全局设置控制
bar.set_global_opts(
    #设置标题名称和位置
    title_opts=TitleOpts(title = "中北地点喜爱程度，ECNUer评分",pos_bottom="1%",pos_right="center"),
    #控制图例
    legend_opts=LegendOpts(is_show=True),
    #显示所有的X轴地点名称，否则只会显示奇数位的名称
    xaxis_opts=AxisOpts(
        axislabel_opts={"interval": "0"}),
    #导入工具模块，可以对柱状图进行简单的操作
    toolbox_opts=ToolboxOpts(is_show=True),
    #导入视觉地图模块，地图默认值为100
    visualmap_opts=VisualMapOpts(is_show=True,
    #设置地图的上下限，最大为5，最小为1
    max_=5,min_=1)
)
bar.render("中北地点喜爱程度.html")