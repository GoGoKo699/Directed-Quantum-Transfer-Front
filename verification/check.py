"""Finite ODE check with a sech-to-the-fourth traveling density."""
import numpy as np
from scipy.integrate import solve_ivp

def simulate(n, x, tolerance):
    w=.22*n**.36
    h=1.8*w
    T=n+x*np.sqrt(n)
    v=max(1.,(n+2*h)/T)
    bonds=np.arange(n)+.5
    extra=np.arange(1,int(32*w)+10)/w

    def logf(z):
        return -4*np.logaddexp(z/2,-z/2)

    def end_rate(z):
        # The argument increases as we step away from the chain.
        return 1/(1+2*np.exp(logf(z+extra)-logf(z)).sum())

    def coefficients(t):
        z=(bonds+h-v*t)/w
        ratio=1/(1+np.exp(-np.diff(logf(z))))
        return np.r_[end_rate(-z[0]),ratio,0.],np.r_[0.,1-ratio,end_rate(z[-1])]

    def flow(t,u):
        a,b=coefficients(t)
        y=-(a+b)*u
        y[1:]+=2*np.sqrt(a[:-1]*b[1:])*u[:-1]
        return y

    for t in np.linspace(0,T,8):
        a,b=coefficients(t)
        assert np.min(a)>=0 and np.min(b)>=0 and np.max(a+b)<=1+1e-12
        u=np.cos(np.arange(n+1)*.173)
        power=2*u@flow(t,u)
        loss=2*np.sum((np.sqrt(a[:-1])*u[:-1]-np.sqrt(b[1:])*u[1:])**2)
        assert abs(power+loss)<1e-9
    duration=(n+2*h)/v
    sol=solve_ivp(flow,(0,duration),np.r_[1.,np.zeros(n)],t_eval=[duration],
                  rtol=tolerance,atol=tolerance*1e-3)
    assert sol.success and np.linalg.norm(sol.y[:,-1])<=1+1e-6
    eta=sol.y[-1,-1]**2
    upper=1 if T>=n else np.exp(2*(n-T-n*np.log(n/T)))
    assert eta<=upper+1e-6
    return eta,upper

for n in (128,256,512):
    for x in (-1,0):
        eta,upper=simulate(n,x,2e-7)
        print(f"links={n}, x={x}, probability={eta:.7f}, upper={upper:.7f}")
assert eta>4/np.e**2
assert abs(simulate(n,0,1e-8)[0]-eta)<2e-5
