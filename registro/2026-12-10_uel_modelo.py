import sys; sys.path.insert(0,'.')
from engine7 import mixture, verdict, apply_modules, shrink
MU_H, MU_A, GPM = 1.60, 1.40, 1.50   # media UEL ~3.0 goles/partido [C UEFA]; reparto local/visitante [E]
TIER = {"ENG":1.12,"ITA":1.08,"ESP":1.08,"GER":1.08,"FRA":1.04,"POR":1.00,"NED":0.96,"BEL":0.96,
        "TUR":0.95,"AUT":0.92,"CZE":0.92,"SCO":0.92,"GRE":0.90,"POL":0.88,"CYP":0.86,"ISR":0.86}
# equipo: (liga, GF, GA) en 5 partidos UEL [C SportPress]; None = N/D
T = {"Leverkusen":("GER",10,1),"Besiktas":("TUR",13,9),"Milan":("ITA",None,None),"Sunderland":("ENG",5,5),
 "Lyon":("FRA",6,7),"USG":("BEL",12,4),"Bournemouth":("ENG",13,3),"Plzen":("CZE",None,None),
 "Benfica":("POR",13,7),"OFI":("GRE",None,None),"RealSociedad":("ESP",10,6),"Torreense":("POR",None,None),
 "Salzburg":("AUT",None,None),"Sparta":("CZE",None,None),"Marseille":("FRA",None,None),"Celta":("ESP",None,None),
 "Anderlecht":("BEL",9,4),"Hoffenheim":("GER",None,None),"Jagiellonia":("POL",None,None),"Palace":("ENG",11,7),
 "HapoelBS":("ISR",None,None),"Juventus":("ITA",15,5),"Omonia":("CYP",None,None),"Celtic":("SCO",None,None)}
def rating(t):
    lg,gf,ga=T[t]; s=TIER[lg]
    if gf is None: return s, 1/s
    att=shrink(gf/5/GPM,5)*s**0.5; de=shrink(ga/5/GPM,5)/s**0.5
    return att, de
# (local, visitante, ajustes_local, ajustes_visit, neutral/sin_publico, nota)
M = [
 ("Leverkusen","Besiktas",{"plantilla":-0.04},{"plantilla":-0.10,"tendencia":+0.03},None),
 ("Milan","Sunderland",{"plantilla":-0.06,"tendencia":+0.04},{"plantilla":-0.15,"contexto":-0.03},None),
 ("Lyon","USG",{"plantilla":-0.08,"tendencia":-0.03},{"tendencia":+0.03},None),
 ("Bournemouth","Plzen",{"plantilla":-0.03,"contexto":-0.03},{"plantilla":-0.02},None),
 ("Benfica","OFI",{"plantilla":-0.05,"tendencia":-0.02},{"plantilla":-0.10,"tendencia":+0.03},None),
 ("RealSociedad","Torreense",{"plantilla":-0.03,"tendencia":-0.05},{"plantilla":-0.05},None),
 ("Salzburg","Sparta",{"plantilla":-0.08,"tendencia":+0.03},{"tendencia":-0.05,"contexto":-0.02},None),
 ("Marseille","Celta",{"plantilla":-0.04,"tendencia":+0.02},{"plantilla":-0.15,"tendencia":-0.04},"sin_publico"),
 ("Anderlecht","Hoffenheim",{"tendencia":+0.04},{"plantilla":-0.06,"tendencia":-0.02},None),
 ("Jagiellonia","Palace",{"tendencia":+0.04},{"plantilla":-0.10,"tendencia":-0.03},None),
 ("HapoelBS","Juventus",{"plantilla":-0.04,"tendencia":-0.05},{"plantilla":-0.08,"contexto":-0.03},"neutral"),
 ("Omonia","Celtic",{"plantilla":-0.12,"tendencia":-0.04},{"plantilla":-0.05,"tendencia":+0.04,"matchup":+0.05},None),
]
for h,a,adjh,adja,venue in M:
    ah,dh=rating(h); aa,da=rating(a)
    mh,ma=MU_H,MU_A
    if venue=="neutral": mh=ma=1.5
    if venue=="sin_publico": mh,ma=1.55,1.45
    lh=mh*ah*da; la=ma*aa*dh
    lh2,_=apply_modules(lh,adjh); la2,_=apply_modules(la,adja)
    v=verdict(mixture(lh2,la2,sigma=0.18,n=1500))
    print(f"{h:12} {a:11} λ {lh2:.2f}-{la2:.2f} | {v['1']*100:.0f}/{v['X']*100:.0f}/{v['2']*100:.0f} | {v['resultado']} {v['marcador']} {v['confianza']}")
