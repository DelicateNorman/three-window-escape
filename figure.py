"""The proposed geometry and a slice of its limiting score."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from verify import score

ink,teal,red="#183452","#017771","#b34720"
fig=plt.figure(figsize=(10,3.9),facecolor="white")
fig.text(.02,.9,"Three equal absorbing arcs",weight="bold",fontsize=15,color=ink)
fig.text(.449,.9,"Moving the opposite window",weight="bold",fontsize=15,color=ink)
x=fig.add_axes([.01,.06,.355,.765])
def arc(l,r,c,w):
    t=np.linspace(l,r,401)*2*np.pi
    x.plot(np.cos(t),np.sin(t),lw=w,c=c,solid_capstyle="butt")
a=.055
A=1.41776957
B=1.10355811
arc(0,1,ink,1.6)
x.plot([-1,1],[0,0],ls="--",c="#8499a8",lw=1)
for i,(z,c) in enumerate(zip([0,a*A,.5+a*B],[teal,teal,red])):
    arc(z,z+a,c,8)
    t=2*np.pi*(z+a/2)
    x.text(1.21*np.cos(t),1.21*np.sin(t),str(i+1),ha="center",va="center",weight="bold",color=c)
x.set(xlim=(-1.4,1.4),ylim=(-1.31,1.31),aspect="equal")
x.axis("off")
fig.text(.184,.045,"Width  0.055 turns",color=ink,fontsize=10,ha="center")
ax=fig.add_axes([.53,.19,.43,.6])
v=np.arange(8500,13501,25)
y=np.array([float(score([2,0,1,100000000,141776957,int(z)*10000])) for z in v])
ax.plot(v/10000,y,lw=2.4,color=red)
ax.scatter([B],[.25965783481],c=ink,zorder=4,s=35)
ax.annotate("0.259657835",xy=(B,.25965783481),xytext=(1.045,.267),color=ink,fontsize=10,
            arrowprops=dict(arrowstyle="-",color=ink))
ax.spines[['top','right']].set_visible(False)
ax.set(xlabel="Drift B   (window widths)",ylabel="Scaled late tail",xlim=(.85,1.35))
ax.tick_params(colors=ink)
ax.grid(axis='y',alpha=.22)
fig.savefig("windows.png",dpi=185)
