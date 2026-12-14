# AI-assisted (ChatGPT/Codex), checked against the assessment's Check yourself values.
import sys,os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from charts import load_sales,SOURCE
from viz_utils import CATEGORIES,CATEGORY_COLOURS,PALETTE,GREY
def monthly_mix(sales):
    s=sales.assign(month=sales.date.dt.strftime('%Y-%m')); p=s.pivot_table(index='month',columns='category',values='revenue',aggfunc='sum',fill_value=0).reindex(columns=CATEGORIES); return p.div(p.sum(axis=1),axis=0).mul(100).round(1)
def story_chart(mix):
    fig,ax=plt.subplots(figsize=(10,5)); x=range(len(mix));
    for c in CATEGORIES:
        col=PALETTE['orange'] if c=='Cold Coffee' else GREY; lw=3 if c=='Cold Coffee' else 1.4; ax.plot(list(x),mix[c],color=col,linewidth=lw); ax.text(len(mix)-.7,mix[c].iloc[-1],c,fontsize=8,color=col)
    peak=mix['Cold Coffee'].idxmax(); low=mix['Cold Coffee'].idxmin(); ax.annotate(f"Peak: {mix.loc[peak,'Cold Coffee']}%",(list(mix.index).index(peak),mix.loc[peak,'Cold Coffee']),xytext=(2,22),arrowprops={'arrowstyle':'->'}); ax.annotate(f"Low: {mix.loc[low,'Cold Coffee']}%",(list(mix.index).index(low),mix.loc[low,'Cold Coffee']),xytext=(8,14),arrowprops={'arrowstyle':'->'}); ax.set(title='Cold Coffee share peaks at 19.5% in May, then falls sharply',xlabel='Month in 2025',ylabel='Share of monthly revenue (%)',xticks=list(x),xticklabels=mix.index); ax.set_ylim(bottom=0); ax.tick_params(axis='x',rotation=45); fig.text(.01,.01,SOURCE,fontsize=8); fig.tight_layout(rect=(0,.04,1,1)); return fig
def main(argv=None):
    mix=monthly_mix(load_sales()); os.makedirs('out',exist_ok=True); f=story_chart(mix); f.savefig('out/story.png',dpi=150); plt.close(f); print(f"Cold Coffee share: Jan {mix.iloc[0]['Cold Coffee']:.1f}%, peak {mix['Cold Coffee'].idxmax()} {mix['Cold Coffee'].max():.1f}%, low {mix['Cold Coffee'].idxmin()} {mix['Cold Coffee'].min():.1f}%"); print('Saved out/story.png'); return 0
if __name__=='__main__': sys.exit(main())
