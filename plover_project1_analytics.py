import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
import os
NAVY,TEAL,AMBER,RED,LGREY,SLATE="#1B3A5C","#00897B","#FF8F00","#C62828","#F5F5F5","#546E7A"
OUT=os.path.join(os.path.dirname(__file__),"chart_p2.png")

# Trade Compliance & Documentation -- Scientific Instruments & Lab Equipment (Ch.90)
# Seed 1772 | Plover Transport Canada | App 627
SEED=1772; BC=98.0; BE=3.2
rng=np.random.default_rng(SEED); months=np.arange(1,25)
compliance=(BC+rng.normal(0,0.9,24)).clip(90,100)
exceptions=(BE+rng.normal(0,0.7,24)).clip(0.5)
pk_m=int(np.argmax(compliance))+1; pk_c=round(float(compliance[np.argmax(compliance)]),2)
tr_m=int(np.argmin(exceptions))+1; tr_e=round(float(exceptions[np.argmin(exceptions)]),2)
print(f"Compliance base={BC}%  peak M{pk_m}={pk_c}%  Exception trough M{tr_m}={tr_e}%")
fig,(ax1,ax2)=plt.subplots(2,1,figsize=(11.5,4),dpi=150,sharex=True)
fig.patch.set_facecolor(LGREY); ax1.set_facecolor(LGREY); ax2.set_facecolor(LGREY)
ax1.plot(months,compliance,color=TEAL,linewidth=2,marker="o",markersize=3)
ax1.axhline(BC,color=RED,linestyle="--",linewidth=1.2,label=f"Base Compliance {BC}%")
ax1.set_ylabel("Compliance Rate (%)",color=SLATE); ax1.legend(fontsize=8); ax1.set_ylim(85,101)
ax1.set_title("Plover Transport -- Trade Compliance & Documentation",color=NAVY,fontweight="bold",fontsize=10)
ax2.plot(months,exceptions,color=AMBER,linewidth=2,marker="s",markersize=3)
ax2.axhline(BE,color=RED,linestyle="--",linewidth=1.2,label=f"Base Exceptions {BE}%")
ax2.set_ylabel("Exception Rate (%)",color=SLATE); ax2.set_xlabel("Month",color=SLATE)
ax2.legend(fontsize=8)
plt.tight_layout(); plt.savefig(OUT,dpi=150,bbox_inches="tight"); plt.close(); print("chart_p1.png saved")
