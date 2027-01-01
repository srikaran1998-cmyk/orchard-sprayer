import math, itertools, json, sys
g=9.81
def hull(pts):
    pts=sorted(set(pts))
    if len(pts)<3: return pts
    def half(ps):
        h=[]
        for p in ps:
            while len(h)>=2 and (h[-1][0]-h[-2][0])*(p[1]-h[-2][1])-(h[-1][1]-h[-2][1])*(p[0]-h[-2][0])<=0: h.pop()
            h.append(p)
        return h
    lo=half(pts); up=half(pts[::-1]); return lo[:-1]+up[:-1]
def tipping(sup, cg, m, wind_F=0.0, wind_z=0.0, wind_dir=(0,1), slope_deg=0.0, slope_dir=(0,1)):
    """sup: [(x,y)] mm. cg: (x,y,z) mm. Returns the worst edge and its factor."""
    P=[(p[0]/1000,p[1]/1000) for p in sup]; H=hull(P)
    cx,cy,cz=cg[0]/1000,cg[1]/1000,cg[2]/1000
    W=m*g
    th=math.radians(slope_deg); sx,sy=slope_dir
    n=math.hypot(sx,sy) or 1; sx,sy=sx/n,sy/n
    # gravity component down-slope acts horizontally at the CG height
    Fg_h=W*math.sin(th); Fg_v=W*math.cos(th)
    wx,wy=wind_dir; n=math.hypot(wx,wy) or 1; wx,wy=wx/n,wy/n
    worst=None
    for i in range(len(H)):
        a=H[i]; b=H[(i+1)%len(H)]
        ex,ey=b[0]-a[0],b[1]-a[1]; L=math.hypot(ex,ey)
        if L<1e-9: continue
        # outward normal (hull is counter-clockwise)
        nx,ny=ey/L,-ex/L
        d=(cx-a[0])*nx+(cy-a[1])*ny        # CG distance outside(+)/inside(-) the edge
        lever=-d                            # restoring lever arm
        rest=Fg_v*lever
        over=wind_F*(wx*nx+wy*ny)*wind_z/1000 + Fg_h*(sx*nx+sy*ny)*cz
        if over<=0: f=float('inf')
        else: f=rest/over
        if worst is None or f<worst[0]: worst=(f,(a,b),lever,rest,over)
    return worst
def wind_on_mast(v, heel_z=1.970, top_z=17.210, od=(0.3556,0.3239,0.2730), seg=(6.1,4.43,4.43), head_A=0.35, Cd=1.2, gust=1.0):
    """Returns total force N and its height above ground."""
    rho=1.16; q=0.5*rho*(v*gust)**2
    # three stacked segments of the extended mast
    zs=heel_z; F=0.0; M=0.0
    for d,L in zip(od,seg):
        f=q*Cd*d*L; z=zs+L/2
        F+=f; M+=f*z; zs+=L
    fh=q*Cd*head_A*1.0; F+=fh; M+=fh*(top_z+0.5)
    return F, M/F
if __name__=="__main__":
    print(wind_on_mast(10.0))
