"""Memory in motion 04: existing reciprocal chiral exchange (RX).
Autonomous history/replay and receiver-path holonomy. No new feedback or kernel
parameters; illustrative positive exchange parameters set to one, no native jumps.
Fourier Galerkin calculations + independent closed-form tent correlation.
Run: OPENBLAS_NUM_THREADS=1 python memory_motion_probe_04.py > memory_motion_probe_04_results.json
"""
import math, json
import numpy as np
from scipy.integrate import solve_ivp, simpson
from scipy.linalg import expm
from threadpoolctl import threadpool_limits
import sympy as sp

R = math.sqrt(7)/2*(math.sqrt(3)/12+math.sqrt(6)/4)/(1+math.sqrt(3)/2)
L=2*math.pi*R; T=L; width=L/32; m=2/(3*width)
th=math.atan(2/math.sqrt(3)); centers=np.array([L/2-R*th,L/2+R*th]); sep=centers[1]-centers[0]
# c=G=eta_N=eta_R=alpha_N=beta_R=1. No added T channels; RX only.
mu=.5; gamma=.5
K=np.array([[math.sqrt(2),math.sqrt(2),math.sqrt(3)], [math.sqrt(2),math.sqrt(2),-math.sqrt(3)]])/math.sqrt(7)
def crossmat(w):
    a,b,c=w
    return np.array([[0,-c,b],[c,0,-a],[-b,a,0]])
A=np.array([-1j*gamma*crossmat(k) for k in K]); kcross=np.cross(*K)
def gen(v): return np.einsum('i,ijk->jk',v,A)
def det(x,y):return x[0]*y[1]-x[1]*y[0]
assert np.allclose(A[0]@A[1]-A[1]@A[0],-gamma**2*crossmat(kcross))
assert np.linalg.norm(K@kcross)<1e-15
assert abs(np.linalg.norm(kcross)-math.sin(2*th))<1e-15

# Exact algebra independent of floating numerical runs, using sin/cos symbols.
x,y=sp.symbols('x y',real=True)
Ks=sp.Matrix([[sp.sqrt(2),sp.sqrt(2),sp.sqrt(3)],[sp.sqrt(2),sp.sqrt(2),-sp.sqrt(3)]])/sp.sqrt(7)
a=sp.Matrix([1,x,1]); b=sp.Matrix([0,y,0]); fs=Ks*a.cross(b)
Ps=Ks*(3*sp.eye(3)-a*a.T-b*b.T)*Ks.T
expr=sp.factor(sp.Matrix.hstack(fs,Ps*fs).det())
expected=12*sp.sqrt(6)/49*y**2*(x-1)
assert sp.rem(sp.Poly(sp.expand(expr-expected),x),sp.Poly(x*x+y*y-1,x)).as_expr()==0

# Real autocorrelation of the retained periodic triangular tents.
def corr(delta):
    u=np.abs((np.asarray(delta)+L/2)%L-L/2)/width
    return np.where(u<=1,2/3-u*u+u**3/2,np.where(u<=2,(2-u)**3/6,0.))/width

def response(t):
    t=np.asarray(t)
    d=centers[:,None]-centers[None,:]
    return .5*(corr(d-t[...,None,None])+corr(d+t[...,None,None]))

# This is a kinematic comparison of allowed receiver-coordinate paths,
# not a claim these square loops are autonomous solutions.
def loop(h,reverse=False):
    steps=h*np.array([[1.,0.],[0.,1.],[-1.,0.],[0.,-1.]])
    if reverse:steps=-steps[::-1]
    U=np.eye(3,dtype=complex)
    for step in steps: U=expm(gen(step))@U
    return U

omega0=np.array([1,1j,1],complex)
loops=[]
for h in [.2,.1,.05,.025,.0125]:
    U=loop(h); V=loop(h,True)
    leading=gamma**2*h*h*crossmat(kcross)
    loops.append(dict(side=h,area=h*h,endpoint_difference=float(np.linalg.norm(U@omega0-V@omega0)),
          asymptotic_ratio=float(np.linalg.norm((U-np.eye(3))@omega0)/np.linalg.norm(leading@omega0)),
          relative_matrix_error=float(np.linalg.norm(U-np.eye(3)-leading)/np.linalg.norm(leading)),
          complex_orthogonal_error=float(np.linalg.norm(U.T@U-np.eye(3))),
          inverse_loop_error=float(np.linalg.norm(V@U-np.eye(3)))))

# Autonomous unforced exchange from native chirality; old carrier and old receiver empty.
def run(N,phi,stop,rtol,atol,echo=False):
    n=np.arange(-N,N+1); modes=len(n); k=2*math.pi*n/L
    P=np.sinc(n[:,None]/32)**2*np.exp(-1j*k[:,None]*centers[None,:])/L
    gram=L*(P.conj().T@P).real
    slp=slice(6,6+modes); slr=slice(6+modes,6+2*modes)
    O0=np.array([1,np.exp(1j*phi),1],complex)
    if phi==math.pi/2: O0[1]=1j
    f0=K@np.cross(O0.real,O0.imag)
    p0=K@(np.vdot(O0,O0).real*np.eye(3)-np.outer(O0.real,O0.real)-np.outer(O0.imag,O0.imag))@K.T
    # coefficient of signed receiver area t^6, with unit exchange parameters
    area_coeff=-mu*m**3*det(f0,p0@f0)/288
    pred_vec=gamma**2*area_coeff*np.cross(kcross,O0)
    init=np.zeros(6+2*modes,complex); init[:3]=O0
    def unpack(q):return q[:3],q[3:5].real,q[5].real,q[slp],q[slr]
    def vals(q):
        O,z,S,p,r=unpack(q); yy=L*(P.conj().T@p).real
        f=K@np.cross(O.real,O.imag); drive=f-z
        return O,z,S,p,r,yy,f,drive
    def rhs(t,q):
        O,z,S,p,r,yy,f,drive=vals(q)
        return np.concatenate([-1j*mu*np.cross(K.T@yy,O),yy,[.5*det(z,yy)],-1j*k*r+P@drive,-1j*k*p])
    sol=solve_ivp(rhs,(0,stop),init,rtol=rtol,atol=atol,method='DOP853',dense_output=True)
    if not sol.success: raise RuntimeError(sol.message)
    def obs(t):
        O,z,S,p,r,yy,f,drive=vals(sol.sol(t))
        HN=.5*np.vdot(O,O).real; HC=L/2*(np.vdot(p,p).real+np.vdot(r,r).real); HR=.5*np.dot(z,z)
        straight=expm(gen(z))@O0; residue=O-straight
        predicted=pred_vec*t**6
        return dict(t=t,omega_real=O.real.tolist(),omega_imag=O.imag.tolist(),receiver=z.tolist(),signed_area=float(S),
            area_to_leading=float(S/(area_coeff*t**6)) if t else None,
            native_vs_chord=float(np.linalg.norm(residue)),
            holonomy_relative_error=float(np.linalg.norm(residue-predicted)/np.linalg.norm(predicted)) if t else None,
            holonomy_to_leading=float(np.linalg.norm(residue)/np.linalg.norm(predicted)) if t else None,
            HN=float(HN),HC=float(HC),HR=float(HR),total_error=float(HN+HC+HR-1.5),
            Z2_error=float(abs(np.dot(O,O)-np.dot(O0,O0))),
            y=yy.tolist(),drive=drive.tolist())
    small=[obs(t) for t in (.02,.04,.06,.08,.10,.15,.2) if t<=stop]
    trace=[obs(float(t)) for t in np.linspace(0,stop,401)]
    result=dict(N=N,phi=phi,rtol=rtol,atol=atol,gram_error=float(np.max(abs(gram-m*np.eye(2)))),
        f0=f0.tolist(),det_f_Pf=float(det(f0,p0@f0)),area_leading_coefficient=float(area_coeff),
        holonomy_leading_norm=float(np.linalg.norm(pred_vec)),small_times=small,
        max_energy_residual=max(abs(row['total_error']) for row in trace),max_Z2_residual=max(row['Z2_error'] for row in trace),
        end=trace[-1],steps=len(sol.t)-1)
    if echo:
        # Evaluate one historical source block with exact periodic tent Green kernel,
        # using the actual self-consistent drive f(O)-z from the same trajectory.
        # No causal intervention or attribution of independent later trajectory.
        h=.1
        ts=np.linspace(0,h,2001)
        ds=np.array([vals(sol.sol(float(t)))[-1] for t in ts])
        def component(t):return simpson(np.einsum('tij,tj->ti',response(t-ts),ds),x=ts,axis=0)
        echo_rows=[]
        for t in [h,h+sep,h+T/2,h+T]:
            O,z,S,p,r,yy,f,drive=vals(sol.sol(t)); old=component(t)
            echo_rows.append(dict(t=float(t),history_contribution=old.tolist(),total_y=yy.tolist(),
                contribution_norm=float(np.linalg.norm(old)),native_derivative_contribution=float(np.linalg.norm(-1j*mu*np.cross(K.T@old,O))),
                contribution_to_native_power=float(-f@old),total_native_power=float(-f@yy)))
        result['echo']=dict(early_interval=[0,h],rows=echo_rows,
            early_contribution_vs_full_error=float(np.linalg.norm(component(h)-np.array(echo_rows[0]['total_y']))),
            one_circuit_replay_error=float(np.linalg.norm(component(h+T)-component(h))))
        result['trace']=trace
    return result

with threadpool_limits(limits=1):
    primary=run(256,math.pi/2,T+.1,2e-11,2e-13,True)
    fine=run(512,math.pi/2,T+.1,3e-12,3e-14,True)
    coarse=run(128,math.pi/2,T+.1,2e-11,2e-13,True)
    short=run(512,math.pi/2,.2,2e-13,2e-15)
    coherent=run(256,.2,.3,2e-13,2e-15)

# Independent analytic response checks; equality is analytic modulo floating quadrature.
assert np.allclose(response(0),m*np.eye(2),atol=1e-13)
assert np.allclose(response(T),response(0),atol=1e-13)
assert abs(response(sep)[0,1]-m/2)<1e-13
assert np.linalg.norm(response(T/2))<1e-13
assert fine['max_energy_residual']<1e-8 and fine['max_Z2_residual']<1e-8
assert fine['echo']['one_circuit_replay_error']<1e-12
assert fine['echo']['early_contribution_vs_full_error']<1e-6
assert short['small_times'][0]['holonomy_relative_error']<.03
assert coherent['area_leading_coefficient']>0 and coherent['end']['signed_area']>0
print(json.dumps(dict(model='RX only, no native F jumps, no added T transport channels',parameters=dict(R=R,L=L,c=1,period=T,width=width,gram_m=m,contact_separation=sep,theta=th,
    alpha_N=1,beta_R=1,eta_N=1,eta_R=1,G=1,K=K.tolist()),
    contact_factor=float(np.linalg.norm(kcross)),contact_row_dot=float(K[0]@K[1]),curvature_axis=kcross.tolist(),
    symbolic_det=str(expr),symbolic_det_on_circle=str(expected),
    response_checks={str(t):response(t).tolist() for t in [0,sep,T/2,T]},
    controlled_loops=loops,autonomous=[coarse,primary,fine],short_high_precision=short,coherent_example=coherent),indent=2))
