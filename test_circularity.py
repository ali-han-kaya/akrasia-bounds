"""Does the CIRCULAR procedure actually have zero power, as the manuscript claims?
Procedure under test (what Section 4 says is 'not a test'):
  1. generate data with true bias b>0
  2. fit the NOISE-ONLY model (k, tau) by MLE to those same choices
  3. compute dV using the FITTED k-hat
  4. binomial test: does P(choose immediate) exceed 1/2 where dV(k-hat)>0 ?
If the manuscript is right, power should equal alpha (~0.05). The script asserts
that no bias level pushes it above alpha, that mean k_hat rises with b, and that
it ends up at least twice k_true; it exits non-zero if any check fails.
"""
import sys
import numpy as np
from math import lgamma, log, exp

def sigmoid(x):
    x=np.asarray(x,float); out=np.empty_like(x); p=x>=0
    out[p]=1/(1+np.exp(-x[p])); e=np.exp(x[~p]); out[~p]=e/(1+e); return out

def dV(R_B,t,k,R_A=1.0): return R_B/(1+k*t)-R_A

def binom_tail(kk,n,p0=0.5):
    if kk<=0: return 1.0
    lp,lq=log(p0),log(1-p0); s=0.0
    for x in range(int(kk),int(n)+1):
        s+=exp(lgamma(n+1)-lgamma(x+1)-lgamma(n-x+1)+x*lp+(n-x)*lq)
    return min(s,1.0)

RB=np.array([1.2,1.5,2.0,3.0]); T=np.array([1.,3.,7.,14.,30.,60.])
def design(reps):
    return (np.repeat(np.tile(RB,len(T)),reps), np.repeat(np.repeat(T,len(RB)),reps))

def fit_noise_only(ch,R_B,t):
    """grid MLE over (k,tau) for the noise-only model"""
    ks=np.linspace(0.02,0.40,45); taus=np.linspace(0.3,12,45)
    best=(-1e18,None,None)
    for k in ks:
        d=dV(R_B,t,k)
        for tau in taus:
            p=np.clip(sigmoid(-tau*d),1e-12,1-1e-12)
            ll=float(ch@np.log(p)+(1-ch)@np.log1p(-p))
            if ll>best[0]: best=(ll,k,tau)
    return best[1],best[2]

rng=np.random.default_rng(4242)
print(f"{'b_true':>7} {'n_trials':>9} {'power(circular test)':>21} {'mean k_hat':>11} (k_true=0.10)")
rows=[]
for b in (0.0,0.2,0.35,0.5):
    for reps in (10,):
        R_B,t=design(reps); n=len(R_B); d_true=dV(R_B,t,0.10)
        p_true=sigmoid(-3.0*(d_true-b))
        rej=0; khs=[]; M=120
        for _ in range(M):
            ch=(rng.random(n)<p_true).astype(float)
            kh,th=fit_noise_only(ch,R_B,t); khs.append(kh)
            d_hat=dV(R_B,t,kh); w=d_hat>0
            if w.sum()>0:
                if binom_tail(int(ch[w].sum()),int(w.sum()))<0.05: rej+=1
        power=rej/M; kbar=float(np.mean(khs))
        rows.append((b,n,power,kbar))
        print(f"{b:>7.2f} {n:>9} {power:>21.3f} {kbar:>11.3f}")

# The claims the table is meant to demonstrate.
ALPHA=0.05         # the circular test must stay at its nominal size
K_TRUE=0.10
INFLATION_MIN=2.0  # the manuscript reports ~3x; assert the weaker 2x
failures=[]
for b,_,power,_ in rows:
    if power>ALPHA:
        failures.append(f"circular test power {power:.3f} at b_true={b:.2f} exceeds alpha={ALPHA}")
khats=[kbar for _,_,_,kbar in rows]
if not all(x<y for x,y in zip(khats,khats[1:])):
    failures.append("mean k_hat is not increasing in b_true: "+", ".join(f"{v:.3f}" for v in khats))
k_top=khats[-1]; b_top=rows[-1][0]
if k_top<INFLATION_MIN*K_TRUE:
    failures.append(f"mean k_hat at b_true={b_top:.2f} is {k_top:.3f}, below {INFLATION_MIN}x k_true={K_TRUE}")
if failures:
    for msg in failures: print("FAIL  "+msg)
    sys.exit(1)
print(f"ALL CHECKS PASSED — power <= {ALPHA} at every b_true; mean k_hat increasing: "
      +", ".join(f"{v:.3f}" for v in khats)
      +f" ({k_top/K_TRUE:.2f}x k_true at b_true={b_top:.2f})")
