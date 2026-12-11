"""Plot the accepted N=256 tight-tolerance probe-05 samples; no new solve."""
from pathlib import Path
import hashlib,json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]
source=ROOT/'evidence/replays/memory_motion_probe_05_results.json'
data=json.loads(source.read_text());run=data['replays'][-1]
assert run['N']==256 and not run['empty_external']
rows=run['samples'];t=np.array([x['t'] for x in rows])/data['params']['T']
chi=np.array([x['native_chirality'] for x in rows]);H=np.array([x['stocks'] for x in rows])
assert abs(t[0])<1e-12 and abs(t[-1]-2)<1e-12
out=ROOT/'publication/figures';out.mkdir(exist_ok=True)
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False})
fig,axes=plt.subplots(2,1,figsize=(8.2,5.3),sharex=True,layout='constrained',gridspec_kw={'height_ratios':[1,1.15]})
axes[0].plot(t,chi,color='#2B5797',lw=2,label=r'$w\cdot(\Re\Omega\times\Im\Omega)$')
axes[0].axhline(0,color='0.6',lw=.7);axes[0].set_ylabel('Signed native chirality')
axes[0].set_title('Prepared autonomous RX orbit: one signed period P = 2T')
axes[0].legend(loc='upper right',frameon=False)
for i,label,color in [(0,r'Native $H_N$','#2B5797'),(1,r'Carrier $H_C$','#D06B24'),(2,r'Receiver $H_R$','#26816D')]:axes[1].plot(t,H[:,i],lw=2,label=label,color=color)
axes[1].plot(t,H.sum(axis=1),color='0.25',ls='--',lw=1.3,label=r'Total $H$')
axes[1].set(xlim=(0,2),xlabel=r'Carrier periods $t/T$',ylabel='Trial stock (model units)',ylim=(-.025,1.56),xticks=np.arange(0,2.01,.25))
axes[1].legend(loc='center right',frameon=False,ncol=2)
for ax in axes:
 ax.axvline(1,color='0.6',ls=':',lw=1);ax.grid(axis='x',alpha=.15)
fig.savefig(out/'prepared_autonomous_orbit.pdf',metadata={'Title':'Prepared autonomous RX orbit over two carrier periods','Author':'Hilmir Frimann Halldorsson'})
fig.savefig(out/'prepared_autonomous_orbit.png',dpi=180)
plt.close(fig)
(out/'prepared_autonomous_orbit_provenance.json').write_text(json.dumps(dict(source=source.relative_to(ROOT).as_posix(),source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),record='replays[-1]',N=256,rtol=run['rtol'],atol=run['atol'],samples=len(rows),time_over_T=[float(t[0]),float(t[-1])],new_simulation=False,quantities=['signed native chirality','native stock','carrier stock','receiver stock','total stock'],max_recorded_energy_residual=run['max_energy_residual']),indent=2))
print('Rendered existing 257-point orbit record over 0 <= t/T <= 2.')
