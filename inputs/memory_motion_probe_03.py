"""Memory in motion 03: dormant order in an existing causal exchange candidate.
Uses RX + T boundary equations in their exact first-delay slab, with the original
finite tents and circle. No physical calibration, changes to native map, or
production code. Prepared delay profiles, not a common empty-prehistory launch.
Run with Python, NumPy and SciPy. Prints JSON. Fourier Galerkin approximation
in carrier arclength; delay profiles are handled analytically in this slab.
"""
import json, math
import numpy as np
from scipy.integrate import solve_ivp
from threadpoolctl import threadpool_limits

Kc = math.sqrt(3)/12+math.sqrt(6)/4
R = math.sqrt(7)/2*Kc/(1+math.sqrt(3)/2)
L = 2*math.pi*R
width = L/32
th = math.atan(2/math.sqrt(3))
centres = np.array([L/2-R*th,L/2+R*th])
m = 2/(3*width)
# Declared example, model units. Old native feedback/receiver and new near
# coupling are positive; no native discrete jumps during this exchange slab.
alpha=beta=etaN=etaR=kappa=c=ce=G=1.
mu=etaN/(2*alpha)
K=G*np.array([[math.sqrt(2),math.sqrt(2),math.sqrt(3)],
              [math.sqrt(2),math.sqrt(2),-math.sqrt(3)]])/math.sqrt(7)
v=np.array([1.,-1.])/math.sqrt(2)
a0=np.ones(3,dtype=complex)
w=K.T@v
v_cross=np.cross(w,a0).real
coef=mu*math.sqrt(2)*kappa*m*v_cross
# The actual G-arc delay bound from W/T at width 1, c_e=1.
delay_floor=297/5000/ce
end=.055
assert end<delay_floor

def experiment(N,delta,dt,pole=1,rtol=2e-11,atol=2e-13):
    """Initial u_- = J(Bv,0) times two signed adjacent rectangular pulses
    on travel-time interval (delta,delta+2dt); u_+ and zeta initially zero.
    Before theta_min: far c=0, zeta=0; incoming b is the initial profile.
    Exact near force = -kappa**2 Q + sqrt(2)kappa J*b.
    The boundary a is computed for energy accounting, not fed back early.
    """
    assert 0<=delta and delta+2*dt<=end<delay_floor
    n=np.arange(-N,N+1); modes=len(n); k=2*math.pi*n/L
    profiles=np.sinc(n[:,None]/32)**2*np.exp(-1j*k[:,None]*centres[None,:])/L
    gram=L*(profiles.conj().T@profiles).real
    initial_stock=m*dt
    # Omega[3], old z[2], p Fourier, r Fourier, emitted u_+ stock scalar.
    init=np.zeros(6+2*modes,dtype=complex);init[:3]=a0
    slp=slice(5,5+modes);slr=slice(5+modes,5+2*modes)
    def unpack(x):return x[:3],x[3:5].real,x[slp],x[slr]
    def rhs(h):
        def fun(t,x):
            omega,z,p,r=unpack(x)
            y=L*(profiles.conj().T@p).real
            f=K@np.cross(omega.real,omega.imag)
            native=-1j*mu*np.cross(K.T@y,omega)
            dz=etaR/beta*y
            dp=-1j*c*k*r+profiles@(etaN*f-etaR*z+math.sqrt(2)*kappa*h*v)-kappa*kappa*p
            dr=-1j*c*k*p-kappa*kappa*r
            normQ=L*(np.vdot(p,p).real+np.vdot(r,r).real)
            # 1/2||a||^2, a=sqrt(2)kappa JQ-b. b retains exact tent norm,
            # including Fourier tail outside the Galerkin approximation.
            Eout=kappa*kappa*normQ-math.sqrt(2)*kappa*h*float(v@y)+.5*h*h*m
            return np.concatenate([native,dz,dp,dr,[Eout]])
        return fun
    segments=[];state=init.copy()
    # Exact silent initial solution, no integration before packet reaches near boundary.
    for start,stop,h in [(delta,delta+dt,pole),(delta+dt,delta+2*dt,-pole),(delta+2*dt,end,0)]:
        if stop<=start:continue
        sol=solve_ivp(rhs(h),(start,stop),state,method='DOP853',rtol=rtol,atol=atol,dense_output=True)
        if not sol.success:raise RuntimeError(sol.message)
        segments.append((start,stop,sol));state=sol.y[:,-1]
    def at(t):
        if t<=delta:return init.copy()
        for start,stop,sol in segments:
            if t<=stop+1e-14:return sol.sol(min(t,stop))
        raise ValueError(t)
    def obs(t,x):
        omega,z,p,r=unpack(x)
        y=L*(profiles.conj().T@p).real
        HN=alpha/2*np.vdot(omega,omega).real
        HC=L/2*(np.vdot(p,p).real+np.vdot(r,r).real)
        HR=beta/2*np.dot(z,z)
        rem=m/2*max(0.,min(2*dt,delta+2*dt-t))
        Htr=rem+x[-1].real
        ch=np.cross(omega.real,omega.imag)
        return {'t':float(t),'omega_real':omega.real.tolist(),'omega_imag':omega.imag.tolist(),
                'native_displacement':float(np.linalg.norm(omega-a0)), 'chirality':ch.tolist(),
                'chirality_norm':float(np.linalg.norm(ch)), 'ports_y':y.tolist(),'z':z.tolist(),
                'native_credit':float(HN-1.5),'native_credit_from_imaginary':float(alpha*np.dot(omega.imag,omega.imag)),
                'HN':float(HN),'HC':float(HC),'HR':float(HR),'Htransport':float(Htr),
                'total_error':float(HN+HC+HR+Htr-1.5-initial_stock),
                'Z2_error':float(abs(np.dot(omega,omega)-3)),
                'reality_error':float(max(np.max(abs(p-np.conj(p[::-1]))),np.max(abs(r-np.conj(r[::-1])))))}
    ts=np.unique(np.r_[np.linspace(0,end,111),delta,delta+dt,delta+2*dt])
    trace=[obs(t,at(t)) for t in ts]
    return {'N':N,'delta':delta,'pulse_duration':dt,'polarity':pole,
            'gram':gram.tolist(),'gram_error':float(np.max(abs(gram-m*np.eye(2)))),
            'initial_transport_stock':initial_stock,
            'analytic_leading_endpoint_imaginary':(-pole*coef*dt*dt).tolist(),
            'endpoint':obs(delta+2*dt,at(delta+2*dt)),
            'first_pulse_endpoint':obs(delta+dt,at(delta+dt)),
            'sample_015':obs(.015,at(.015)),
            'sample_025':obs(.025,at(.025)),
            'sample_055':obs(end,at(end)),
            'max_total_error':max(abs(row['total_error']) for row in trace),
            'max_Z2_error':max(row['Z2_error'] for row in trace),
            'max_reality_error':max(row['reality_error'] for row in trace),
            'trace':trace},at,unpack

with threadpool_limits(limits=1):
    convergence=[]
    for N in (32,64,128,256,512):
        record,_,_=experiment(N,.01,.015)
        convergence.append({k:v for k,v in record.items() if k!='trace'})
    A,atA,unpack=experiment(512,.01,.015)
    B,atB,_=experiment(512,.01,.015,-1)
    late,atL,_=experiment(512,.02,.015)
    tighter,_,_=experiment(512,.01,.015,rtol=2e-13,atol=2e-15)
    timings=[]
    for dt in (.015,.0075,.00375,.001875,.0009375):
        r,_,_=experiment(512,.01,dt)
        imag=np.array(r['endpoint']['omega_imag'])
        pred=-coef*dt**2
        timings.append({'pulse_duration':dt,'contrast_norm':2*float(np.linalg.norm(imag)),
                        'ratio_to_asymptotic':float(np.linalg.norm(imag)/np.linalg.norm(pred)),
                        'relative_vector_error':float(np.linalg.norm(imag-pred)/np.linalg.norm(pred)),
                        'endpoint_native_credit':r['endpoint']['native_credit'],
                        'leading_native_credit':float(alpha*np.dot(pred,pred)),
                        'energy_error':r['max_total_error']})
    symmetry_errors=[];shift_errors=[]
    for t in np.linspace(0,end,111):
        a,za,pa,ra=unpack(atA(t));b,zb,pb,rb=unpack(atB(t))
        symmetry_errors.append(max(np.linalg.norm(a-np.conj(b)),np.linalg.norm(za+zb),np.linalg.norm(pa+pb),np.linalg.norm(ra+rb)))
    for t in np.linspace(.02,end,71):
        a,za,pa,ra=unpack(atA(t-.01));b,zb,pb,rb=unpack(atL(t))
        shift_errors.append(max(np.linalg.norm(a-b),np.linalg.norm(za-zb),np.linalg.norm(pa-pb),np.linalg.norm(ra-rb)))

assert max(symmetry_errors)<1e-11 and max(shift_errors)<1e-9
assert A['max_total_error']<1e-9 and A['max_Z2_error']<1e-9
assert A['endpoint']['native_credit']>0 and late['endpoint']['native_credit']>0
assert late['sample_015']['native_displacement']==0 < A['sample_015']['native_displacement']
assert late['sample_025']['native_displacement']<A['sample_025']['native_displacement']
assert abs(A['endpoint']['native_credit']-convergence[-2]['endpoint']['native_credit'])<1e-8
assert abs(A['endpoint']['native_credit']-tighter['endpoint']['native_credit'])<1e-10
assert timings[-1]['relative_vector_error']<.005
output={'scope':'First delay slab of existing augmented exchange candidate, exact delay startup and finite Fourier carrier approximation. New declared preloaded transport profiles; no native discrete jumps, not physical clock calibration.',
        'parameters':{'R':R,'L':L,'tent_width':width,'m':m,'c':c,'c_e':ce,'delay_lower_bound':delay_floor,'end':end,'K':K.tolist(),'v':v.tolist(),'alpha':alpha,'beta':beta,'eta_N':etaN,'eta_R':etaR,'kappa':kappa},
        'analytic':{'imaginary_coefficient_for_A':(-coef).tolist(),'contrast_norm_coefficient':2*float(np.linalg.norm(coef)),
                    'native_credit_coefficient':float(alpha*np.dot(coef,coef))},
        'convergence':convergence,'A':A,'B':B,'late':late,'tighter_endpoint':tighter['endpoint'],
        'short_pulse_scaling':timings,'max_conjugation_symmetry_error':float(max(symmetry_errors)),
        'max_time_translation_error_old_state':float(max(shift_errors))}
print(json.dumps(output,indent=2))
