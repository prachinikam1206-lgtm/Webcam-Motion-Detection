from motion import df


from bokeh.plotting import figure, show, output_file


p = figure(plot_width=500, plot_height=250,x_axis_type="datetime",sizing_mode="scale_width")
p.yaxis.minor_tick_color=None
p.yaxis.ticker.desired_num_ticks = 1


q=p.quad(left=df["Start"], right=df["End"], bottom=0, top=1, color="green")

output_file("Graph.html")
show(p)