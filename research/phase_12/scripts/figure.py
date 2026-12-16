from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np, csv
from matplotlib import font_manager
path=Path(__file__).resolve().parents[1]
import os
font=Path(os.environ.get("WINDIR","."))/"Fonts/msyh.ttc"
if font.is_file():font_manager.fontManager.addfont(font)
plt.rcParams.update({"font.family":["Microsoft YaHei" if font.is_file() else "Noto Sans CJK SC","DejaVu Sans"],"font.size":12,"axes.unicode_minus":False})
rows=list(csv.DictReader((path/'checks/T38/weighted.csv').open()))
def col(k):return np.array([float(r[k]) for r in rows])
t,n,p=map(col,("T","N","prediction"))
ink="#122C3D";blue="#1366A0";teal="#087F71";gold="#B75B0A"
fig,(a,b)=plt.subplots(2,1,figsize=(10,7),gridspec_kw={"height_ratios":[2.35,1]})
fig.subplots_adjust(left=.08,right=.90,bottom=.14,top=.83,hspace=.32)
fig.text(.08,.92,"Grechuk 22    /    自然高度下的整数点累计数",fontsize=20,weight="bold",color=ink)
fig.text(.08,.868,"每个 (x, y) 计一次，保留 y 的正负号。虚线采用所有不超过 2,000,000 的素数估算局部乘积。",fontsize=11,color="#43566C")
for ax in (a,b):
    ax.spines[:].set_visible(False);ax.tick_params(length=0,pad=7,labelcolor="#40556B",labelsize=10)
    ax.grid(axis="y",color="#DCE4E9",linewidth=.9)
    ax.set_axisbelow(True);ax.set_xlim(.25,38.8);ax.set_xticks([1,5,10,15,20,25,30,35,38])
a.set_ylim(0,267)
a.plot(t,n,".-",lw=2.2,ms=6,label="完整枚举",color=ink)
a.plot(t,p,"--",lw=1.9,color=gold,label="模型  5.865 T")
a.plot(t,col("neg"),color=blue,lw=1.8,label="负 x")
a.plot(t,col("pos"),color=teal,lw=1.8,label="正 x")
for y,c,label in [(249,ink,"249"),(p[-1],gold,"222.88"),(140,blue,"140"),(107,teal,"107")]:
    a.text(38.95,y,label,ha="left",va="center",color=c,weight="bold",fontsize=11)
a.legend(loc="upper left",frameon=False,ncols=2,fontsize=10,labelcolor=ink)
a.tick_params(labelbottom=False)
b.bar(t,n-p,color=[blue if v>=0 else gold for v in n-p],width=.76)
b.axhline(0,color=ink,lw=.75)
b.set_yticks([0,10,20,30]);b.set_ylim(-5,40)
b.text(0,1.07,"完整枚举减去模型预测（对）",color=ink,transform=b.transAxes,fontsize=12)
b.text(38.95,26.12,"+26.12",ha="left",va="center",color=blue,fontsize=11)
fig.text(.895,.071,"高度参数 T",ha="right",fontsize=10,color=ink)
fig.text(.08,.032,"取 |x| ≤ T⁴、|y| ≤ T³。各层数据相互包含。全体计数还包括 x = 0 的两对。",fontsize=10,color="#43566C")
fig.savefig(path/'checks/T38/counts.png',dpi=145)
