import math
rho_a=1.16; mu=1.86e-5; rho_w=1000.0; g=9.81
d0=0.260; U0=32.96; core=6.0*d0; B=6.0   # round free jet, Uc/U0 = B*d0/x beyond core
def Uc(s): return U0 if s<=core else U0*B*d0/s
def Cd(Re):
    if Re<1e-8: return 1e4
    return 24/Re*(1+0.15*Re**0.687)+0.42/(1+42500/Re**1.16) if Re<3e5 else 0.2
def fly(dd, aim_deg, cross=0.0, s_target=6.8, dt=2e-4, tmax=12):
    # local axis s along jet (aim_deg off vertical), droplet in 3D: x horizontal (wind), z vertical
    a=math.radians(aim_deg)
    ux,uz=math.sin(a),math.cos(a)
    px,pz=0.0,0.0
    vx,vz=U0*ux,U0*uz
    t=0.0; m=rho_w*math.pi*dd**3/6; A=math.pi*dd*dd/4
    top=0.0; reached=None
    while t<tmax:
        s=px*ux+pz*uz            # distance along the jet axis
        if s<0: s=0
        u=Uc(s) if s>0 else U0
        # jet air velocity along axis + ambient crosswind in x
        ax_air=u*ux+cross; az_air=u*uz
        rx,rz=ax_air-vx,az_air-vz
        vr=math.hypot(rx,rz); Re=rho_a*vr*dd/mu
        f=0.5*rho_a*Cd(Re)*A*vr
        axd=f*rx/m; azd=f*rz/m-g
        vx+=axd*dt; vz+=azd*dt; px+=vx*dt; pz+=vz*dt; t+=dt
        if pz>top: top=pz
        if reached is None and pz>=s_target: reached=(t,px)
        if vz<0 and pz<top-0.3: break
    return top,reached,px
print("Droplet rise above the nozzle, jet aimed straight up (0 deg) and at 48 deg off vertical")
print(f"{'drop um':>8} {'aim':>5} {'wind m/s':>9} {'peak rise m':>12} {'drift m at peak':>16}")
for dd in (100e-6,150e-6,250e-6,400e-6):
    for aim in (0,48):
        for w in (0.0,2.0):
            top,reached,px=fly(dd,aim,w)
            print(f"{dd*1e6:8.0f} {aim:5.0f} {w:9.1f} {top:12.2f} {px:16.2f}")
print("\nAir alone (centreline velocity of the free jet):")
for s in (1,2,3,4,5,6.25,6.8,8,10):
    print(f"  {s:4.2f} m from the outlet: {Uc(s):5.2f} m/s  (x/d = {s/d0:.1f})")
