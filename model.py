"""Référentiel numérique du TD Hesse. Données fictives, SI en interne."""
import math
import re

A=25e6; H=150.; Z=3000.; TS=12.; G=50.; LAMBDA=2.5
PHI=.12; K=100.; RHO_R=2650.; CP_R=850.; RHO_F=1080.; CP_F=3800.
MU=.00035; TREF=70.; TINJ=70.; Q=.08; R=.10; YEARS=30; HOURS=8000
RE=500.; RW=.10; ETA=.75; DIST=.90; LI=.18; DLE=.80
J_GWH=3.6e12; MD=9.869e-16

def temperature(z_km, gradient=G): return TS+gradient*z_km

def stock(h=H, phi=PHI, gradient=G, tref=TREF):
    v=A*h
    dt=temperature(Z/1000,gradient)-tref
    rock=v*(1-phi)*RHO_R*CP_R*dt
    fluid=v*phi*RHO_F*CP_F*dt
    return rock,fluid

def recovered(h=H, phi=PHI, gradient=G, recovery=R):
    return sum(stock(h,phi,gradient))*recovery/J_GWH

def pressure(k=K): return MU*Q*math.log(RE/RW)/(2*math.pi*k*MD*H)
def pump(k=K): return Q*2*pressure(k)/ETA/1e6

def answers():
    a={f't_{g}_{z}':temperature(z,g) for g in (30,50,65) for z in (1,2,3)}
    v=A*H; rock,fluid=stock(); total=rock+fluid; e=recovered(); p=RHO_F*Q*CP_F*(temperature(3)-TINJ)/1e6
    eb=p*HOURS/1000; el=eb*DIST; pl=p*DIST; vol=Q*3600*HOURS; li=vol*LI/1000; ext=li*DLE
    a.update(flux=LAMBDA*G,volume=v,v_fluid=v*PHI,v_rock=v*(1-PHI),cv_rock=RHO_R*CP_R,cv_fluid=RHO_F*CP_F,cv_mix=(1-PHI)*RHO_R*CP_R+PHI*RHO_F*CP_F,hip_rock=rock/J_GWH,hip_fluid=fluid/J_GWH,hip_j=total,hip_gwh=total/J_GWH,hip_twh=total/J_GWH/1000,fluid_pct=100*fluid/total,hip_12=sum(stock(tref=12))/J_GWH,rec=e,p_avg=e*1000/(YEARS*8760),p_run=e*1000/(YEARS*HOURS),mass_flow=RHO_F*Q,p_th=p,e_gross=eb,e_del=el,p_del=pl,pump_ratio=100*pump()/p,life_energy=eb*YEARS,max_doublets=math.floor(e/(eb*YEARS)),coverage=100*el/200,n_energy=math.ceil(200/el),n_peak=math.ceil(65/pl),brine=vol,li_diss=li,li_ext=ext,lioh=ext*41.96/6.94,dle_e=ext*1000*5/1e6)
    for key,vals in {'recovery':(.05,.20),'h':(75,225),'gradient':(40,60),'phi':(.05,.20)}.items():
        for suffix,val in zip(('low','high'),vals): a[f'{key}_{suffix}']=recovered(**{key:val})
    a['pess']=recovered(h=75,phi=.05,gradient=40,recovery=.05)
    a['opt']=recovered(h=225,phi=.20,gradient=60,recovery=.20)
    for k in (20,100,500):
        a[f'dp_{k}']=pressure(k)/1e5; a[f'pump_{k}']=pump(k)
    return a

def parse_number(value):
    """Virgule décimale, espaces de groupement, e ou ×10^n. Unités exclues."""
    s=str(value).strip().replace('−','-').replace(' ','').replace('\u202f','').replace('\xa0','').replace(',','.')
    s=re.sub(r'[×x*]10\^([+-]?\d+)$',r'e\1',s)
    n=float(s)
    if not math.isfinite(n): raise ValueError('nombre fini requis')
    return n

def feedback(value, target, discrete=False):
    if not str(value).strip(): return 'blank'
    try: n=parse_number(value)
    except (ValueError,TypeError,OverflowError): return 'invalid'
    if discrete: return 'green' if n==target else 'red'
    err=abs(n-target)/max(abs(target),1e-12)
    if err<=.03+1e-12: return 'green'
    if err<=.15+1e-12: return 'amber'
    return 'red'
