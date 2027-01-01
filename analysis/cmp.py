import sys; sys.path.insert(0,".")
import math
from tip import tipping, wind_on_mast
g=9.81
cg_e=(-73,1165,2537); m_e=5743
cg_f=(14,733,2387);  m_f=6743
four=[(2200,-1430),(-2200,-1430),(2200,3530),(-2200,3530)]
layouts={
 "four legs, all down": four,
 "four legs, one rear leg sunk": [(2200,-1430),(-2200,-1430),(-2200,3530)],
 "four legs, one front leg sunk": [(-2200,-1430),(2200,3530),(-2200,3530)],
 "two rear legs + centre front prop": [(2200,3530),(-2200,3530),(0,-4900)],
 "two legs + prop, one rear leg sunk": [(-2200,3530),(0,-4900)],
 "two legs + prop, prop missing": [(2200,3530),(-2200,3530)],
}
dirs={"+x":(1,0),"-x":(-1,0),"+y":(0,1),"-y":(0,-1),"diag":(0.707,0.707),"diag2":(0.707,-0.707)}
print("Worst tipping factor over all eight wind and slope directions, mast up and extended")
print("(5 degrees of slope, 10 m/s wind; a factor below 1 means it goes over, negative means")
print(" the weight alone already sits outside that edge)\n")
print(f"{'layout':38s} {'empty':>9} {'full':>9}")
for name,sup in layouts.items():
    out=[]
    for cg,m in ((cg_e,m_e),(cg_f,m_f)):
        worst=1e9
        for dn,dv in dirs.items():
            Fw,zw=wind_on_mast(10.0)
            r=tipping(sup,cg,m,Fw,zw*1000,dv,5.0,dv)
            if r and r[0]<worst: worst=r[0]
        out.append(worst)
    f=lambda v: ("GOES OVER" if v<1 else f"{v:9.2f}")
    print(f"{name:38s} {f(out[0]):>9} {f(out[1]):>9}")
# vertical load share, nominal, level
def share(sup,cg,m):
    import itertools
    P=[(p[0]/1000,p[1]/1000) for p in sup]; W=m*g
    if len(P)==3:
        (x1,y1),(x2,y2),(x3,y3)=P; cx,cy=cg[0]/1000,cg[1]/1000
        det=(y2-y3)*(x1-x3)+(x3-x2)*(y1-y3)
        a=((y2-y3)*(cx-x3)+(x3-x2)*(cy-y3))/det
        b=((y3-y1)*(cx-x3)+(x1-x3)*(cy-y3))/det
        return [a*W,b*W,(1-a-b)*W]
    return None
print("\nStatic load on each support, two rear legs + centre front prop, level ground:")
for lbl,cg,m in (("empty",cg_e,m_e),("full",cg_f,m_f)):
    s=share([(2200,3530),(-2200,3530),(0,-4900)],cg,m)
    print(f"  {lbl:6s} right rear {s[0]/1000:6.1f} kN   left rear {s[1]/1000:6.1f} kN   front prop {s[2]/1000:6.1f} kN")
    print(f"         foot pressure on a 450 x 450 pad: {max(s[0],s[1])/0.2025/1000:5.1f} kPa")
