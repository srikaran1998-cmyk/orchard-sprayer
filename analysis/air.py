import math, fluids
from fluids.friction import friction_factor
rho=1.16; mu=1.86e-5   # ~30 C air
Q=1.75
stages=[("Stage 1 base",0.3456,1.550),("Stage 2 mid",0.3139,2.900),("Stage 3 top",0.2630,4.430)]
# effective flow lengths: bottom stage carries air up its own length etc. Use full stage lengths 6.1 m each minus overlap sharing
lens=[("Stage 1 base",0.3456,6.10),("Stage 2 mid",0.3139,6.10),("Stage 3 top",0.2630,3.60)]
tot=0; rows=[]
for n,d,L in lens:
    A=math.pi*d*d/4; v=Q/A; Re=rho*v*d/mu
    fd=friction_factor(Re=Re, eD=0.15e-3/d)   # mild steel, light rust
    dp=fd*L/d*rho*v*v/2
    rows.append((n,d,v,Re,fd,L,dp)); tot+=dp
    print(f"{n:14s} d={d*1000:5.1f} v={v:5.2f} Re={Re:.2e} f={fd:.4f} L={L:4.2f} dp={dp:6.1f} Pa")
# annular steps at each overlap: sudden contraction 345.6->313.9 and 313.9->263
def contraction(d1,d2):
    A1=math.pi*d1*d1/4; A2=math.pi*d2*d2/4; v2=Q/A2
    K=0.5*(1-(A2/A1))        # classic sudden contraction
    return K*rho*v2*v2/2, v2, K
for a,b in ((0.3456,0.3139),(0.3139,0.2630)):
    dp,v2,K=contraction(a,b); tot+=dp
    print(f"step {a*1000:.0f}->{b*1000:.0f} K={K:.3f} v2={v2:.2f} dp={dp:5.1f} Pa")
# vaned 90 bend at base (K~0.2 vaned), rotary sleeve joint (K~0.3 guess), inlet cone+transition (K~0.15)
d0=0.3456; A0=math.pi*d0*d0/4; v0=Q/A0
for n,K in (("vaned 90 bend",0.20),("rotary sleeve joint",0.30),("base transition",0.15)):
    dp=K*rho*v0*v0/2; tot+=dp; print(f"{n:20s} K={K} dp={dp:5.1f} Pa")
# nozzle contraction to 260 outlet from 263 bore: negligible; exit velocity head is not a loss but is the jet energy
dN=0.260; AN=math.pi*dN*dN/4; vN=Q/AN
print(f"\nduct losses total {tot:.0f} Pa  (excludes exit velocity head)")
print(f"exit: d={dN*1000:.0f} mm A={AN:.4f} m2 v={vN:.2f} m/s  velocity head={rho*vN*vN/2:.0f} Pa  thrust={rho*Q*vN:.1f} N")
print(f"blower must give {tot:.0f} + {rho*vN*vN/2:.0f} = {tot+rho*vN*vN/2:.0f} Pa total")
print(f"air power = Q*dpTotal = {Q*(tot+rho*vN*vN/2)/1000:.2f} kW ; at 60% fan eff shaft = {Q*(tot+rho*vN*vN/2)/0.6/1000:.2f} kW ; 55% = {Q*(tot+rho*vN*vN/2)/0.55/1000:.2f} kW")
