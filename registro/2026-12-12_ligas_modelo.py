import sys; sys.path.insert(0,'.')
from engine7 import mixture, verdict, apply_modules, shrink
LG = {"PL":(1.48,1.22),"LL":(1.45,1.15),"SA":(1.42,1.18)}   # medias local/visitante [E]
TM = {"PL":1.35,"LL":1.30,"SA":1.30}
# (liga, GF, GA, PJ) [C tablas]; ("ppg", puntos/partidos) cuando no hay goles
T = {"Liverpool":("PL",21,15,14),"Leeds":("PL","ppg",22/14),"ManCity":("PL",27,17,14),"Chelsea":("PL",27,24,14),
 "Fulham":("PL",15,18,14),"Brentford":("PL",26,13,14),"Ipswich":("PL",18,28,14),"Newcastle":("PL",18,20,14),
 "Villarreal":("LL","ppg",24/15),"Rayo":("LL","ppg",18/15),"Malaga":("LL",13,34,15),"Barcelona":("LL",62,18,16),
 "Betis":("LL",27,22,15),"Racing":("LL","ppg",20/15),
 "Cagliari":("SA","ppg",16/14),"Venezia":("SA","ppg",10/14),"Lecce":("SA","ppg",13/14),"Sassuolo":("SA","ppg",9/14),
 "Como":("SA",23,12,14),"Bologna":("SA","ppg",22/14)}
def rating(t):
    v=T[t]; m=TM[v[0]]
    if v[1]=="ppg":
        s=shrink((v[2]/1.37)**0.5,14,16); return s,1/s
    gf,ga,n=v[1:]; return shrink(gf/n/m,n,16), shrink(ga/n/m,n,16)
M=[
 ("SA","Cagliari","Venezia",{"plantilla":-.08,"tendencia":-.03},{"plantilla":-.05,"tendencia":+.03}),
 ("PL","Liverpool","Leeds",{"plantilla":-.10,"fisico":-.04,"tendencia":-.02},{"plantilla":-.05,"tendencia":+.04}),
 ("PL","Fulham","Brentford",{"plantilla":-.08},{"plantilla":-.05}),
 ("PL","Ipswich","Newcastle",{"plantilla":-.04,"tendencia":-.04},{"plantilla":-.05}),
 ("LL","Villarreal","Rayo",{"plantilla":-.04,"fisico":-.02},{"plantilla":-.05}),
 ("PL","ManCity","Chelsea",{"plantilla":-.02,"fisico":-.02,"tendencia":+.03},{"plantilla":-.08,"tendencia":+.02}),
 ("LL","Malaga","Barcelona",{"plantilla":-.08,"tendencia":-.05},{"plantilla":-.12,"fisico":-.02}),
 ("SA","Lecce","Sassuolo",{"plantilla":-.07},{"plantilla":-.08,"contexto":-.04}),
 ("SA","Como","Bologna",{"plantilla":-.10,"fisico":-.04},{"plantilla":-.04}),
 ("LL","Betis","Racing",{"plantilla":-.08,"fisico":-.03},{"plantilla":-.06}),
]
for lg,h,a,x,y in M:
    mh,ma=LG[lg]; ah,dh=rating(h); aa,da=rating(a)
    lh,_=apply_modules(mh*ah*da,x); la,_=apply_modules(ma*aa*dh,y)
    v=verdict(mixture(lh,la,sigma=0.18,n=1500))
    print(f"{h:11} {a:10} λ {lh:.2f}-{la:.2f} | {v['1']*100:.0f}/{v['X']*100:.0f}/{v['2']*100:.0f} | {v['resultado']} {v['marcador']} {v['confianza']}")
