"""Flow diagrams for the Fall 2026 semester report.
Run: python figs.py  -> writes fig_shapaaa.png/.svg and fig_sslhan.png/.svg
Edit the step text in the two flow(...) calls at the bottom."""
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams['svg.fonttype']='none'  # keep SVG text as editable text
from matplotlib.patches import FancyBboxPatch
def flow(steps,color,fname,title):
    n=len(steps); fig,ax=plt.subplots(figsize=(10,2.1),dpi=200); ax.axis('off')
    w,h,gap=1.7,1.15,0.38; ax.set_xlim(-0.08,n*w+(n-1)*gap+0.08); ax.set_ylim(-0.2,1.6)
    for i,(head,sub) in enumerate(steps):
        x=i*(w+gap)
        ax.add_patch(FancyBboxPatch((x,0.1),w,h,boxstyle="round,pad=0.02,rounding_size=0.08",fc=color+'22',ec=color,lw=1.4))
        ax.add_patch(plt.Circle((x+0.16,0.1+h-0.13),0.09,color=color,zorder=3))
        ax.text(x+0.16,0.1+h-0.13,str(i+1),ha='center',va='center',fontsize=8.5,weight='bold',color='white',zorder=4)
        ax.text(x+w/2+0.08,0.1+h*0.62,head,ha='center',va='center',fontsize=10.5,weight='bold',color='#1b1b1b',wrap=True)
        ax.text(x+w/2,0.1+h*0.26,sub,ha='center',va='center',fontsize=8.5,color='#444444')
        if i<n-1: ax.annotate('',xy=(x+w+gap-0.04,0.1+h/2),xytext=(x+w+0.04,0.1+h/2),arrowprops=dict(arrowstyle='->',color='#555555',lw=1.4))
    ax.text(0,1.45,title,fontsize=11,weight='bold',color=color)
    plt.savefig(fname,bbox_inches='tight',facecolor='white')
    plt.savefig(fname.replace('.png','.svg'),bbox_inches='tight',facecolor='white'); plt.close()
flow([("Census record","one sentence\nper fact"),("LLM risk score","chance income\n> $50,000"),("Shapley value","effect on accuracy\nand fairness"),("Steer attention","turn each sentence\nup or down"),("Score again","compare accuracy\nand fairness")],
     '#2E7D32','fig_shapaaa.png','Shap AAA: Shapley-guided attention')
flow([("Unlabeled EKGs","~800,000 records\n(MIMIC-IV-ECG)"),("Split into beats","300 samples\naround each beat"),("Hide and refill","hide up to 30%,\nmodel redraws it"),("Few labels","1%, 10% or 100%\nof PTB-XL labels"),("Diagnosis","plus a score\nfor each beat")],
     '#2A8C8C','fig_sslhan.png','SSL-HAN: Self-Supervised Learning Hierarchical Attention Network for EKGs')
