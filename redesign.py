# AI-assisted (ChatGPT/Codex), checked against the assessment's Check yourself values.
import sys,os,math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from charts import load_sales,SOURCE
from viz_utils import *
DEUTAN=[[.367322,.860646,-.227968],[.280085,.672501,.047413],[-.011820,.042940,.968881]]
def weekday_weekend(sales):
    d=sales.groupby(["outlet","date"]).revenue.sum().rename("revenue").reset_index(); d["kind"]=d.date.dt.dayofweek.map(lambda x:"Weekend" if x>=5 else "Weekday"); return {k:int(round(v)) for k,v in d.groupby("kind").revenue.mean().items()}
def lie_factor(v1,v2,axis_min=0):
    return round((((v2-axis_min)-(v1-axis_min))/(v1-axis_min))/((v2-v1)/v1),2)
def monthly_items(sales):
    s=sales[sales.category.isin(["Filter Coffee","Cold Coffee"])].assign(month=sales.date.dt.strftime("%Y-%m")); return s.pivot_table(index="month",columns="category",values="items",aggfunc="sum",fill_value=0).reindex(columns=["Filter Coffee","Cold Coffee"]).astype(int)
def city_share(sales): return (sales.groupby("city").revenue.sum()/sales.revenue.sum()*100).round(1).sort_values(ascending=False)
def relative_luminance(colour):
    vals=[v/255 for v in hex_to_rgb(colour)]; vals=[v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4 for v in vals]; return round(.2126*vals[0]+.7152*vals[1]+.0722*vals[2],4)
def contrast_ratio(c1,c2):
    a,b=sorted([relative_luminance(c1),relative_luminance(c2)],reverse=True); return round((a+.05)/(b+.05),2)
def simulate_deuteranopia(colour):
    c=[v/255 for v in hex_to_rgb(colour)]; lin=[v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4 for v in c]; out=[sum(row[i]*lin[i] for i in range(3)) for row in DEUTAN]; out=[max(0,min(1,v)) for v in out]; rgb=[round((12.92*v if v<=.0031308 else 1.055*v**(1/2.4)-.055)*255) for v in out]; return rgb_to_hex(rgb)
def colour_distance(c1,c2): return round(math.dist(hex_to_rgb(c1),hex_to_rgb(c2)),1)
def _fig(title,x,y):
    f,a=plt.subplots(figsize=(8,5)); a.set(title=title,xlabel=x,ylabel=y); f.text(.01,.01,SOURCE,fontsize=8); f.tight_layout(rect=(0,.04,1,1)); return f,a
def fix_chart1(ww):
    f,a=_fig("Weekends earn 19% more per outlet-day","Day type","Average revenue per outlet-day (₹)"); ks=list(ww); vs=[ww[k] for k in ks]; bars=a.bar(ks,vs,color=[PALETTE['blue'],PALETTE['orange']]); a.set_ylim(bottom=0); [a.text(b.get_x()+b.get_width()/2,b.get_height(),f"₹{v:,}",ha="center",va="bottom") for b,v in zip(bars,vs)]; return f
def fix_chart2(items):
    f,a=_fig("Filter Coffee sells more cups in every month","Month","Items sold (cups)"); a.plot(items.index,items["Filter Coffee"],color=CATEGORY_COLOURS['Filter Coffee']); a.plot(items.index,items['Cold Coffee'],color=CATEGORY_COLOURS['Cold Coffee']); a.annotate("Filter Coffee",(items.index[-1],items.iloc[-1,0]),xytext=(6,0),textcoords='offset points',va='center',fontsize=8); a.annotate("Cold Coffee",(items.index[-1],items.iloc[-1,1]),xytext=(6,0),textcoords='offset points',va='center',fontsize=8); a.set_ylim(bottom=0); a.tick_params(axis='x',rotation=45); f.tight_layout(rect=(0,.04,.84,1)); return f
def fix_chart3(share):
    f,a=_fig("Chennai contributes the largest revenue share","Revenue share (%)","City"); s=share.sort_values(); bars=a.barh(s.index,s.values,color=PALETTE['blue']); a.set_xlim(0,100); [a.text(b.get_width()+.4,b.get_y()+b.get_height()/2,f"{v:.1f}%",va="center") for b,v in zip(bars,s.values)]; return f
def main(argv=None):
    s=load_sales(); ww=weekday_weekend(s); items=monthly_items(s); share=city_share(s); os.makedirs('out',exist_ok=True); print(f"Weekday Rs {ww['Weekday']}, weekend Rs {ww['Weekend']}: lie factor {lie_factor(ww['Weekday'],ww['Weekend'],38000):.2f} (axis from 38000), {lie_factor(ww['Weekday'],ww['Weekend'],0):.1f} (axis from 0)"); may=items.loc['2025-05']; print(f"May 2025: Filter Coffee {may['Filter Coffee']} cups, Cold Coffee {may['Cold Coffee']} cups (ratio {may['Filter Coffee']/may['Cold Coffee']:.2f})"); print('City share: '+', '.join(f'{k} {v:.1f}%' for k,v in share.items())); print(f"Contrast on white: yellow #F0E442 {contrast_ratio('#F0E442','#FFFFFF'):.2f}, navy #1F3864 {contrast_ratio('#1F3864','#FFFFFF'):.2f}"); r,g=simulate_deuteranopia('#D62728'),simulate_deuteranopia('#2CA02C'); print(f"Deuteranopia: red -> {r}, green -> {g}, distance {colour_distance('#D62728','#2CA02C'):.1f} -> {colour_distance(r,g):.1f}"); b,o=simulate_deuteranopia('#0072B2'),simulate_deuteranopia('#E69F00'); print(f"Deuteranopia: blue -> {b}, orange -> {o}, distance {colour_distance('#0072B2','#E69F00'):.1f} -> {colour_distance(b,o):.1f}");
    for i,f in enumerate([fix_chart1(ww),fix_chart2(items),fix_chart3(share)],1): f.savefig(f'out/fixed{i}.png',dpi=150); plt.close(f)
    return 0
if __name__=='__main__': sys.exit(main())
