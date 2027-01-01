import math
import openseespy.opensees as ops
E=210e9; rho=7850.0; G=81e9
segs=[(0.3556,0.005,6.10),(0.3239,0.005,6.10),(0.2730,0.005,3.60)]  # od, wall, length of the extended mast
head=90.0   # kg at the top: head, nozzles, tilt drive
ops.wipe(); ops.model('basic','-ndm',2,'-ndf',3)
n=1; ops.node(n,0.0,0.0); ops.fix(1,1,1,1)
z=0.0; nodes=[(1,0.0)]; els=[]
for od,t,L in segs:
    idd=od-2*t; A=math.pi/4*(od**2-idd**2); I=math.pi/64*(od**4-idd**4)
    k=10
    for i in range(k):
        z+=L/k; n+=1; ops.node(n,0.0,z); nodes.append((n,z))
        ops.geomTransf('Linear',n) if False else None
        els.append((n-1,n,A,I))
ops.geomTransf('Linear',1)
for j,(a,b,A,I) in enumerate(els,start=1):
    ops.element('elasticBeamColumn',j,a,b,A,E,I,1,'-mass',rho*A)
ops.mass(n,head,head,0.0)

import openseespy.opensees as o
ops.system('BandGeneral'); ops.numberer('RCM'); ops.constraints('Plain'); ops.integrator('LoadControl',1.0); ops.algorithm('Linear'); ops.analysis('Static')
w2=ops.eigen('-fullGenLapack',3)
for i,w in enumerate(w2,1):
    f=math.sqrt(w)/(2*math.pi); print(f"  mode {i}: {f:.3f} Hz   period {1/f:.2f} s")
# static tip deflection under the 10 m/s wind pressure, as a check against the stress test
rho_a=1.16; Cd=1.2; v=10.0; q=0.5*rho_a*v*v
ops.timeSeries('Linear',1); ops.pattern('Plain',1,1)
z_prev=0.0; idx=1
for od,t,L in segs:
    k=10; w=q*Cd*od*(L/k)
    for i in range(k):
        ops.load(idx+1,w,0.0,0.0); idx+=1
ops.load(n,q*Cd*0.35,0.0,0.0)
ops.system('BandGeneral'); ops.numberer('RCM'); ops.constraints('Plain')
ops.integrator('LoadControl',1.0); ops.algorithm('Linear'); ops.analysis('Static'); ops.analyze(1)
tip=ops.nodeDisp(n,1)
print(f"\n  tip deflection at a steady 10 m/s: {tip*1000:.0f} mm")
print(f"  hand check, uniform load on a stepped cantilever is roughly wL^4/8EI of the base section:")
od,t,L=segs[0]; idd=od-2*t; I=math.pi/64*(od**4-idd**4); H=z
wline=q*Cd*0.32
print(f"    wL^4/8EI with the base section over the full {H:.1f} m = {wline*H**4/(8*E*I)*1000:.0f} mm (an underestimate: the upper tubes are thinner)")
