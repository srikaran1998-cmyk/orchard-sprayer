import math
rho_a=1.16; mu=1.86e-5; rho_w=1000.0; g=9.81
def Cd(Re):
    if Re<1e-8: return 1e4
    if Re>3e5: return 0.2
    return 24/Re*(1+0.15*Re**0.687)+0.42/(1+42500/Re**1.16)
def vt(dd):
    v=0.01
    for _ in range(300):
        Re=rho_a*v*dd/mu; v=math.sqrt(4*rho_w*g*dd/(3*rho_a*max(Cd(Re),1e-6)))
    return v
print("Droplets released at the 17.75 m outlet, once they have left the jet (no air assistance):")
print(f"{'drop um':>8} {'terminal m/s':>13} {'fall time s':>12} " + " ".join(f"{w:>9}" for w in ("1 m/s","2 m/s","4 m/s","10 m/s")))
for dd in (50e-6,100e-6,150e-6,250e-6,400e-6):
    v=vt(dd); t=17.75/v
    row=" ".join(f"{w*t:9.1f}" for w in (1,2,4,10))
    print(f"{dd*1e6:8.0f} {v:13.3f} {t:12.1f} {row}")
print("\n(the four right-hand columns are the downwind drift in metres before the droplet reaches the ground)")
# jet in crossflow: deflection of the jet axis, Pratte & Baines z/d = A (x/d)^(1/3) R^(2/3), A~2.05
U0=32.96; d0=0.260
print("\nHow far the jet axis is pushed sideways by a steady breeze, 6.25 m along it:")
for w in (1,2,4,10):
    R=U0/w
    # solve for lateral x when along-axis distance is 6.25 m
    s=6.25
    xo=0.0
    for _ in range(200):
        # z along jet, x lateral: z/d=2.05*(x/d)^(1/3)*R^(2/3)  -> x = d*((z/d)/(2.05*R**(2/3)))**3
        z=math.sqrt(max(s*s-xo*xo,0))
        xo=d0*((z/d0)/(2.05*R**(2/3)))**3
    print(f"  breeze {w:4.1f} m/s: jet axis pushed about {xo:5.2f} m sideways (velocity ratio {R:.1f})")
