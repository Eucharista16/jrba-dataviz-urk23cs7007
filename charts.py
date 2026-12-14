# AI-assisted (ChatGPT/Codex), checked against the assessment's Check yourself values.
import sys, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from viz_utils import CATEGORIES,CATEGORY_COLOURS,PALETTE,GREY
SOURCE="Source: Thenkoodu Kaapi sales data, 2025"
def load_sales(path="data/daily_sales.csv"): return pd.read_csv(path,parse_dates=["date"])
def load_bills(path="data/bills.csv"): return pd.read_csv(path,parse_dates=["date"])
def load_weather(path="data/weather.csv"): return pd.read_csv(path,parse_dates=["date"])
def monthly_revenue(sales): return sales.assign(month=sales.date.dt.strftime("%Y-%m")).groupby("month").revenue.sum().astype(int).sort_index()
def outlet_revenue(sales): return sales.groupby("outlet").revenue.sum().astype(int).sort_values(ascending=False)
def category_mix(sales):
    p=sales.pivot_table(index="outlet",columns="category",values="revenue",aggfunc="sum",fill_value=0).reindex(columns=CATEGORIES); p=p.div(p.sum(axis=1),axis=0).mul(100).round(1); return p.loc[outlet_revenue(sales).index]
def bill_stats(bills):
    a=bills.amount; return {"bills":int(a.count()),"median":int(a.median()),"q1":int(a.quantile(.25)),"q3":int(a.quantile(.75)),"mean":round(float(a.mean()),2),"pct_over_1000":round(float((a>1000).mean()*100),1)}
def temp_vs_cold_coffee(sales,weather):
    cold=sales[sales.category=="Cold Coffee"][["date","outlet","city","items"]].rename(columns={"items":"cold_coffee_items"}); df=cold.merge(weather[["date","city","max_temp_c"]],on=["date","city"])[["date","outlet","city","max_temp_c","cold_coffee_items"]]; return df,round(float(df.max_temp_c.corr(df.cold_coffee_items)),2)
def _base(title,x,y):
    fig,ax=plt.subplots(figsize=(8,5)); ax.set(title=title,xlabel=x,ylabel=y); fig.text(.01,.01,SOURCE,fontsize=8); fig.tight_layout(rect=(0,.04,1,1)); return fig,ax
def chart_q1(monthly):
    fig,ax=_base("Revenue rose to a May peak before easing","Month in 2025","Revenue (₹)"); ax.plot(monthly.index,monthly.values,marker="o",color=PALETTE["blue"]); ax.tick_params(axis="x",rotation=45); ax.set_ylim(bottom=0); return fig
def chart_q2(outlets):
    fig,ax=_base("T Nagar earns the most","Revenue (₹)","Outlet"); s=outlets.sort_values(); ax.barh(s.index,s.values,color=PALETTE["blue"]); ax.set_xlim(left=0); ax.tick_params(axis="y",labelsize=8); fig.subplots_adjust(left=.30); return fig
def chart_q3(mix):
    fig,ax=_base("Filter Coffee leads revenue at every outlet","Outlet","Revenue share (%)"); mix.plot(kind="bar",stacked=True,ax=ax,color=[CATEGORY_COLOURS[c] for c in CATEGORIES]); ax.set_ylim(0,100); ax.tick_params(axis='x',labelrotation=40,labelsize=8); ax.legend(ncol=1,fontsize=8,loc='center left',bbox_to_anchor=(1.02,.5),frameon=False); fig.tight_layout(rect=(0,.05,.76,1)); return fig
def chart_q4(bills,stats):
    fig,ax=_base("Most bills are below ₹500","Bill amount (₹)","Number of bills"); ax.hist(bills.amount,bins=list(range(0,1001,50)),color=PALETTE["sky"],edgecolor=PALETTE["blue"]); ax.set_xlim(0,1000); ax.set_ylim(bottom=0); ax.axvline(stats["median"],color=PALETTE["vermillion"],label="Median"); ax.axvline(stats["mean"],color=PALETTE["green"],label="Average"); ax.legend(); return fig
def chart_q5(df,r):
    fig,ax=_base(f"Warmer days align with more cold coffee (r = {r:.2f})","Maximum temperature (°C)","Cold Coffee items (cups)"); ax.scatter(df.max_temp_c,df.cold_coffee_items,color=PALETTE["orange"],alpha=.45); return fig
def main(argv=None):
    sales=load_sales(); bills=load_bills(); weather=load_weather(); monthly=monthly_revenue(sales); outlets=outlet_revenue(sales); mix=category_mix(sales); stats=bill_stats(bills); df,r=temp_vs_cold_coffee(sales,weather); os.makedirs("out",exist_ok=True)
    print(f"Rows: {len(sales)} (outlets {sales.outlet.nunique()}, days {sales.date.nunique()})"); print(f"Total revenue: Rs {int(sales.revenue.sum())}"); print(f"Best month: {monthly.idxmax()} (Rs {monthly.max()}), lowest: {monthly.idxmin()} (Rs {monthly.min()})"); print(f"Top outlet: {outlets.index[0]} (Rs {outlets.iloc[0]})"); print(f"Bills: median Rs {stats['median']}, average Rs {stats['mean']:.2f}, over Rs 1000: {stats['pct_over_1000']:.1f}%"); print(f"Temperature vs cold coffee: r = {r:.2f}")
    for i,fig in enumerate([chart_q1(monthly),chart_q2(outlets),chart_q3(mix),chart_q4(bills,stats),chart_q5(df,r)],1): fig.savefig(f"out/q{i}.png",dpi=150); plt.close(fig)
    return 0
if __name__=="__main__": sys.exit(main())
