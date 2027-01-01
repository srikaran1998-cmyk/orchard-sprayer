import math
import sys; sys.path.insert(0,".");
from tip import tipping, wind_on_mast
g=9.81
# Saved short-mast version 1798752857-17d7 (1,000 L tank)
cases_old={
 "mast up, extended, empty":   ((-73,1165,2537), 5743),
 "mast up, extended, full":    ((14,733,2387),   6743),
}
four=[(2200,-1430),(-2200,-1430),(2200,3530),(-2200,3530)]
two_prop=[(2200,3530),(-2200,3530),(0,-4900)]
two_only=[(2200,3530),(-2200,3530)]
one_sunk=[(-2200,3530),(0,-4900)]
F,zh=wind_on_mast(10.0); Fg,zg=wind_on_mast(10.0,gust=1.4)
print(f"Wind on the extended mast at 10 m/s: {F:.0f} N at {zh:.2f} m above ground")
print(f"With a 1.4 gust factor: {Fg:.0f} N at {zg:.2f} m\n")
dirs={"sideways (+x)":(1,0),"to the rear (+y)":(0,1),"forward (-y)":(0,-1),"diagonal":(0.707,0.707)}
for layout,sup in (("four legs",four),("two rear legs + front prop",two_prop),("two rear legs only",two_only),("one rear leg sunk + prop",one_sunk)):
    print(f"--- {layout} ---")
    for name,(cg,m) in cases_old.items():
        for dn,dv in dirs.items():
            for slope,wind,lbl in ((3,10,"3 deg, 10 m/s"),(5,10,"5 deg, 10 m/s"),(3,14,"3 deg, 14 m/s gust")):
                Fw,zw=wind_on_mast(wind)
                r=tipping(sup,cg,m,Fw,zw*1000,dv,slope,dv)
                if r is None: continue
                f=r[0]
                flag="" if f>1.5 else ("  <-- FAILS" if f<1.0 else "  <-- thin")
                if f==float('inf'): continue
                print(f"  {name:28s} {dn:17s} {lbl:18s} factor {f:6.2f}{flag}")
    print()
