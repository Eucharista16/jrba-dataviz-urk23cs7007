# AI-assisted (ChatGPT/Codex), checked against the assessment's Check yourself values.
import sys,os
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from charts import load_sales,load_bills
from viz_utils import CATEGORIES,CATEGORY_COLOURS,PALETTE,format_inr
DAYS=['Mon','Tue','Wed','Thu','Fri','Sat','Sun']
def outlet_options(sales): return ['All outlets']+sorted(sales.outlet.unique().tolist())
def panel_data(sales,bills,outlet='All outlets'):
    if outlet!='All outlets': sales=sales[sales.outlet==outlet]; bills=bills[bills.outlet==outlet]
    monthly=sales.assign(month=sales.date.dt.strftime('%Y-%m')).groupby('month').revenue.sum().astype(int); cats=sales.groupby('category').revenue.sum().reindex(CATEGORIES,fill_value=0).sort_values().astype(int); b=bills.assign(day=bills.date.dt.dayofweek.map(dict(enumerate(DAYS)))); heat=b.pivot_table(index='day',columns='hour',values='bill_id',aggfunc='count',fill_value=0).reindex(index=DAYS,columns=range(6,23),fill_value=0).astype(int); return monthly,cats,heat
def build_dashboard(sales,bills):
    opts=outlet_options(sales); fig=make_subplots(rows=2,cols=2,specs=[[{'colspan':2},None],[{},{}]],subplot_titles=('Monthly revenue','Revenue by category','Bills by day and hour'));
    for oi,opt in enumerate(opts):
        m,c,h=panel_data(sales,bills,opt); vis=oi==0
        fig.add_trace(go.Scatter(x=m.index,y=m.values,mode='lines+markers',name=opt,visible=vis,customdata=[format_inr(v) for v in m.values],hovertemplate='%{x}<br>Revenue: %{customdata}<extra></extra>'),row=1,col=1)
        fig.add_trace(go.Bar(x=c.values,y=c.index,orientation='h',name=opt,visible=vis,marker_color=[CATEGORY_COLOURS[z] for z in c.index],customdata=[format_inr(v) for v in c.values],hovertemplate='%{y}<br>Revenue: %{customdata}<extra></extra>'),row=2,col=1)
        fig.add_trace(go.Heatmap(z=h.values,x=list(h.columns),y=h.index,name=opt,visible=vis,colorscale=[[0,'#FFFFFF'],[1,PALETTE['blue']]],hovertemplate='%{y}, %{x}: %{z} bills<extra></extra>'),row=2,col=2)
    buttons=[]
    for i,opt in enumerate(opts):
        mask=[j//3==i for j in range(len(opts)*3)]; buttons.append(dict(label=opt,method='update',args=[{'visible':mask},{'title.text':f'Thenkoodu Kaapi — {opt}'}]))
    fig.update_layout(title=f'Thenkoodu Kaapi — {opts[0]}',updatemenus=[dict(buttons=buttons,active=0,x=1,y=1.18)],height=760,template='plotly_white',showlegend=False); fig.update_yaxes(rangemode='tozero',row=1,col=1,title='Revenue (₹)'); fig.update_xaxes(title='Month',row=1,col=1); fig.update_xaxes(rangemode='tozero',title='Revenue (₹)',row=2,col=1); fig.update_yaxes(title='Category',row=2,col=1); fig.update_xaxes(title='Hour',row=2,col=2); return fig
def write_dashboard(fig,path='docs/index.html'):
    os.makedirs(os.path.dirname(path) or '.',exist_ok=True); fig.write_html(path,include_plotlyjs='cdn',full_html=True); return path
def main(argv=None):
    fig=build_dashboard(load_sales(),load_bills()); p=write_dashboard(fig); print(f'Dashboard: {len(fig.data)} traces, {len(fig.layout.updatemenus[0].buttons)} outlet options'); print(f'Saved {p} ({os.path.getsize(p)/1024:.0f} KB)'); return 0
if __name__=='__main__': sys.exit(main())
