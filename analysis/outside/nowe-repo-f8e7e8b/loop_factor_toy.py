import numpy as np, math
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
P16=16*math.pi**2
# one-loop SM, V = lam (H^dag H)^2, g1 in SU(5) normalisation; toy (L0) inputs at mu = Mt
g10,g20,g30,yt0,lam0,Mt0 = 0.4626,0.6478,1.1666,0.9369,0.12604,172.69
def beta(t,y,k):
    g1,g2,g3,yt,lam=y; c=1/(P16*k); gp2=0.6*g1**2
    return [c*4.1*g1**3, c*(-19/6)*g2**3, c*(-7)*g3**3,
            c*yt*(4.5*yt**2-8*g3**2-2.25*g2**2-0.85*g1**2),
            c*(24*lam**2+12*lam*yt**2-6*yt**4-3*lam*(3*g2**2+gp2)+0.375*(2*g2**4+(g2**2+gp2)**2))]
T=math.log(1e19/Mt0)
def minlam(yt,k):
    s=solve_ivp(beta,(0,T),[g10,g20,g30,yt,lam0],args=(k,),rtol=1e-8,atol=1e-10,dense_output=True)
    ts=np.linspace(0,T,4000); l=s.sol(ts)[4]; i=l.argmin(); return l[i], Mt0*math.exp(ts[i])
yc1=brentq(lambda y:minlam(y,1)[0],0.85,0.97)
for k in (0.90,0.95,0.98,0.99,1.00,1.01,1.02,1.05,1.10):
    yc=brentq(lambda y:minlam(y,k)[0],0.80,1.05); dM=Mt0*(yc-yc1)/yt0
    print(f"{k:5.2f}   {yc:.4f}   {dM:+7.2f}   {minlam(yc,k)[1]:.1e}")
