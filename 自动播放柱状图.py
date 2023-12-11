from pyecharts.charts import Bar,Timeline
from pyecharts.options import LabelOpts
from pyecharts.globals import ThemeType

bar1 =Bar()
bar2 =Bar()
bar3 =Bar()

bar1.add_xaxis(["中国","美国","英国"])
bar1.add_yaxis("GDP",[40,40,40])
bar1.reversal_axis()

bar2.add_xaxis(["中国","美国","英国"])
bar2.add_yaxis("GDP",[50,50,50])
bar2.reversal_axis()

bar3.add_xaxis(["中国","美国","英国"])
bar3.add_yaxis("GDP",[70,60,60])
bar3.reversal_axis()

time_line = Timeline(
   { "theme":ThemeType.LIGHT}
)
time_line.add(bar1,"点1")
time_line.add(bar2,"点2")
time_line.add(bar3,"点3")
time_line.add_schema(
    play_interval=1000,
    is_timeline_show=True,
    is_auto_play=True,
    is_loop_play=True
)
time_line.render("时间线test.html")