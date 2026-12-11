from pathlib import Path
import json,math,sys
import numpy as np
from scipy.optimize import brentq
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1];EV=ROOT/'evidence'
sys.path.insert(0,str(ROOT/'inputs'))
import memory_motion_probe_05 as ref
def load(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def compare(a,b,path=''):
    out=[]
    if isinstance(a,dict) and isinstance(b,dict):
        for k in a.keys()|b.keys():
            if k not in a or k not in b:out.append(dict(path=path+'/'+k,kind='missing'))
            else:out.extend(compare(a[k],b[k],path+'/'+k))
    elif isinstance(a,list) and isinstance(b,list):
        if len(a)!=len(b):out.append(dict(path=path,kind='length',old=len(a),new=len(b)))
        for i,(x,y) in enumerate(zip(a,b)):out.extend(compare(x,y,path+'/'+str(i)))
    elif isinstance(a,(float,int)) and isinstance(b,(float,int)):
        if a!=b:out.append(dict(path=path,old=a,new=b,abs_difference=abs(a-b)))
    elif a!=b:out.append(dict(path=path,old=a,new=b,kind='text'))
    return out
diff=[]
for n in range(2,6):
    old=load(ROOT/f'inputs/memory_motion_probe_{n:02d}_results.json')
    new=load(EV/(f'replays/probe{n:02d}_conda.stdout' if n<5 else 'replays/memory_motion_probe_05_results.json'))
    dd=compare(old,new);(EV/f'probe{n:02d}_numeric_differences.json').write_text(json.dumps(dd,indent=2))
    numeric=[d for d in dd if 'abs_difference' in d];diff.append(dict(probe=n,difference_count=len(dd),largest_absolute=sorted(numeric,key=lambda d:-d['abs_difference'])[:5],non_numeric=[d for d in dd if 'kind' in d][:10]))
(EV/'reproduction_comparison.json').write_text(json.dumps(diff,indent=2))
bal=ref.balance(.4,32);D=bal['A2'];H=load(EV/'replays/memory_motion_probe_05_results.json')['replays'][-1]['initial_total']
delta=np.arccosh(2*H/D)/ref.k
V=lambda Z:Z*Z/2+D/2*np.cosh(ref.k*(Z+delta))
Vp=lambda Z:Z+D*ref.k/2*np.sinh(ref.k*(Z+delta))
Zstar=brentq(Vp,-delta,0);left=brentq(lambda Z:V(Z)-H,-3*delta,Zstar)
kappa=1+D*ref.k**2/2*np.cosh(ref.k*(Zstar+delta))
def S(w,N=8192):
    n=np.arange(-N,N+1);kn=2*np.pi*n/ref.L
    bh=np.sinc(n/32)**2*np.exp(-1j*kn[:,None]*ref.centers).sum(axis=1)/(np.sqrt(2)*ref.L)
    return np.sum(ref.L*abs(bh)**2/(w*w-kn*kn))
roots=[]
for n in range(5):
    lo=2*np.pi*n/ref.L+1e-7;hi=2*np.pi*(n+1)/ref.L-1e-7
    root=brentq(lambda w:kappa*S(w)-1,lo,hi)
    roots.append(dict(angular_frequency=root,period=2*np.pi/root,period_over_T=2*np.pi/root/ref.T))
j=.836115539817684;a=.99
resolution=[]
for tol in [1e-8,1e-12,np.finfo(float).eps*j]:
    resolution.append(dict(memory_absolute_resolution=tol,last_adjacent_update_separation_above_resolution=math.floor(math.log(tol/(j*(1-a)))/math.log(a))))
summary=dict(prepared_D=D,H=H,removed_stock=H-1.2422575630156865,removed_fraction=(H-1.2422575630156865)/H,matched_norm=np.sqrt(2*H),matched_delta=delta,matched_J=-D,accessible_interval=[left,0],potential_minimum_Z=Zstar,potential_minimum=V(Zstar),potential_curvature=kappa,linearized_symmetric_frequencies=roots,ema_resolution=resolution)
(EV/'derived_constants.json').write_text(json.dumps(summary,indent=2))
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False})
fig,ax=plt.subplots(2,2,figsize=(10,6.7),layout='constrained')
for name,label in [('matched_offset','Matched offset'),('phase_0.2','Near coherent')]:
    p=np.load(EV/f'launch_{name}_N64_60T.npz');ts=p['t']/ref.T
    ax[0,0].plot(ts,p['relative_return'],lw=.7,label=label)
ax[0,0].set(xlabel='Carrier circuits t/T',ylabel='Relative full-state distance',title='Empty launches: no close full return');ax[0,0].legend()
p=np.load(EV/'launch_matched_offset_N64_60T.npz');ts=p['t'];x=p['state'];Z=ref.v@x[6:8]
ax[0,1].plot(ts/ref.T,Z,lw=.7);ax[0,1].axhline(0,color='k',lw=.5);ax[0,1].set(xlabel='Carrier circuits t/T',ylabel='Receiver Z',title='Offset leaf stays on one side of Z=0')
ft=abs(np.fft.rfft((Z-Z.mean())*np.hanning(len(Z))));freq=np.fft.rfftfreq(len(Z),ts[1]-ts[0])
ax[1,0].plot(freq*ref.T,ft/ft.max(),lw=1);ax[1,0].set(xlim=(0,5),xlabel='Frequency × T',ylabel='Relative spectral amplitude',title='Multiple endogenous frequencies')
for name,label in [('symmetric_carrier','Symmetric, same leaf'),('antisymmetric_carrier','Reflection breaking'),('native_offset','Native offset, different C')]:
    pp=np.load(EV/f'perturb_{name}_N64.npz');ax[1,1].plot(pp['t']/ref.period,pp['orbital_distance'],label=label)
ax[1,1].set(xlabel='Signed periods t/P',ylabel='Distance modulo orbit phase',title='Bounded 20-period perturbation evidence');ax[1,1].legend(fontsize=8)
fig.savefig(EV/'research_summary.png',dpi=180);fig.savefig(EV/'research_summary.pdf');plt.close(fig)
print(json.dumps(summary,indent=2))
