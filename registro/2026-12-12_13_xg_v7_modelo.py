import sys; sys.path.insert(0,'.')
from engine7 import mixture, verdict, apply_modules, shrink
# Medias por equipo/partido y reparto local/visitante [E]
LG={"PL":(1.55,1.25,1.40),"LL":(1.45,1.15,1.30),"SA":(1.42,1.18,1.30)}
# Por equipo: (liga, ataque_total, defensa_total, PJ, fuente_ataque, fuente_defensa)  xG si existe; si no, goles [C notas]
D={
# Premier (Squawka/Opta, 14 PJ)
"Liverpool":("PL",23.48,18.25,14,"xG","xGA"),"Leeds":("PL",20.59,14.88,14,"xG","xGA"),
"Fulham":("PL",18.75,19.81,14,"xG","xGA"),"Brentford":("PL",20.84,21.98,14,"xG","xGA"),
"Ipswich":("PL",14.68,24.89,14,"xG","xGA"),"Newcastle":("PL",17.34,21.68,14,"xG","xGA"),
"ManCity":("PL",23.56,16.19,14,"xG","xGA"),"Chelsea":("PL",19.51,20.82,14,"xG","xGA"),
"Arsenal":("PL",22.39,14.45,14,"xG","xGA"),"Bournemouth":("PL",23.03,15.75,14,"xG","xGA"),
"Brighton":("PL",25.33,18.73,14,"xG","xGA"),"Everton":("PL",19.77,21.06,14,"xG","xGA"),
"Sunderland":("PL",17.82,20.50,14,"xG","xGA"),"Forest":("PL",20.88,17.35,14,"xG","xGA"),
"Coventry":("PL",15.23,22.49,14,"xG","xGA"),"Villa":("PL",20.39,22.16,14,"xG","xGA"),
"Palace":("PL",18.04,27.33,14,"xG","xGA"),"ManUtd":("PL",22.88,24.17,14,"xG","xGA"),
# LaLiga (oddalerts xG; goles donde falta)
"Barcelona":("LL",47.47,13.83,16,"xG","xGA"),"RealMadrid":("LL",35.08,17.8,15,"xG","xGA"),
"Atletico":("LL",28.76,19.46,16,"xG","xGA"),"Malaga":("LL",14.94,27.95,15,"xG","xGA"),
"Villarreal":("LL",26.78,None,15,"xG",None),"Athletic":("LL",24.51,16*14/15,14,"xG","GA"),
"RealSociedad":("LL",22.89,None,16,"xG",None),"Betis":("LL",22.84,22,15,"xG","GA"),
"Racing":("LL",24,35,15,"G","GA"),"Getafe":("LL",8,24,15,"G","GA"),
"Rayo":("LL",None,28,15,None,"GA"),"Valencia":("LL",None,None,15,None,None),
"Depor":("LL",None,None,15,None,None),"Osasuna":("LL",None,None,15,None,None),
# Serie A (statz.ai xG; goles donde falta)
"Inter":("SA",36.6,16.0,14,"xG","xGA"),"Roma":("SA",34.5,17.5,14,"xG","xGA"),
"Napoli":("SA",25.6,17.7,14,"xG","xGA"),"Bologna":("SA",21.6,18.7,14,"xG","xGA"),
"Como":("SA",21.8,17.9,14,"xG","xGA"),"Lazio":("SA",20.7,16.5,14,"xG","xGA"),
"Milan":("SA",30,14.3,14,"G","xGA"),"Fiorentina":("SA",20.8,30,14,"xG","GA"),
"Venezia":("SA",21.8,26,14,"xG","GA"),"Lecce":("SA",16.7,27,14,"xG","GA"),
"Sassuolo":("SA",16.1,33,14,"xG","GA"),"Torino":("SA",14.9,22,14,"xG","GA"),
"Cagliari":("SA",13.5,21,14,"xG","GA"),"Parma":("SA",11.9,26,14,"xG","GA")}
def rat(t):
    lg,a,d,n,fa,fd=D[t]; m=LG[lg][2]
    k_a = 8 if fa=="xG" else 16; k_d = 8 if fd=="xGA" else 16
    att = shrink(a/n/m,n,k_a) if a is not None else 1.0
    de  = shrink(d/n/m,n,k_d) if d is not None else 1.0
    return att,de
G=[ # (día, hora UTC, liga, local, visitante, ajustes local, ajustes visitante)
("SAB","15:00","PL","Liverpool","Leeds",{"plantilla":-.10,"fisico":-.04},{"plantilla":-.05,"tendencia":+.03}),
("SAB","15:00","PL","Fulham","Brentford",{"plantilla":-.08},{"plantilla":-.05}),
("SAB","15:00","PL","Ipswich","Newcastle",{"plantilla":-.04,"tendencia":-.03},{"plantilla":-.05}),
("SAB","15:15","LL","Villarreal","Rayo",{"plantilla":-.04,"fisico":-.02},{"plantilla":-.05}),
("SAB","17:00","SA","Lecce","Sassuolo",{"plantilla":-.07},{"plantilla":-.08,"contexto":-.04}),
("SAB","17:30","PL","ManCity","Chelsea",{"plantilla":-.02,"fisico":-.02,"tendencia":+.02},{"plantilla":-.08}),
("SAB","17:30","LL","Malaga","Barcelona",{"plantilla":-.08,"tendencia":-.05},{"plantilla":-.12,"fisico":-.02}),
("SAB","19:45","SA","Como","Bologna",{"plantilla":-.10,"fisico":-.04},{"plantilla":-.04}),
("SAB","20:00","LL","Betis","Racing",{"plantilla":-.08,"fisico":-.03},{"plantilla":-.06}),
("DOM","11:30","SA","Lazio","Roma",{"plantilla":-.05},{"plantilla":-.06,"fisico":-.01}),
("DOM","13:00","LL","Atletico","Valencia",{"plantilla":-.15,"fisico":-.02},{"plantilla":-.08}),
("DOM","14:00","PL","Arsenal","Bournemouth",{"plantilla":-.04,"tendencia":-.03},{"plantilla":-.04,"fisico":-.03}),
("DOM","14:00","PL","Brighton","Everton",{"plantilla":-.08,"fisico":-.02},{"plantilla":-.03}),
("DOM","14:00","PL","Sunderland","Forest",{"plantilla":-.12,"fisico":-.04},{"plantilla":-.06}),
("DOM","14:00","SA","Inter","Torino",{"plantilla":-.10,"fisico":-.02},{"plantilla":-.03}),
("DOM","15:15","LL","Depor","Athletic",{"plantilla":-.02,"tendencia":+.02},{"plantilla":-.08}),
("DOM","16:30","PL","Coventry","Villa",{"plantilla":-.08},{"plantilla":-.05}),
("DOM","17:00","SA","Parma","Fiorentina",{"plantilla":-.08},{"plantilla":-.04,"tendencia":+.02}),
("DOM","17:30","LL","RealSociedad","Getafe",{"plantilla":-.05,"fisico":-.03,"tendencia":-.03},{"plantilla":-.12,"fisico":-.03}),
("DOM","19:00","PL","Palace","ManUtd",{"plantilla":-.10,"fisico":-.05},{"plantilla":-.08,"contexto":-.03}),
("DOM","19:45","SA","Napoli","Milan",{"plantilla":-.08},{"plantilla":-.08,"fisico":-.04,"tendencia":+.02}),
("DOM","20:00","LL","RealMadrid","Osasuna",{"plantilla":-.05,"fisico":-.01,"tendencia":+.02},{"plantilla":-.06}),
]
rows=[]
for day,hr,lg,h,a,x,y in G:
    mh,ma,_=LG[lg]; ah,dh=rat(h); aa,da=rat(a)
    full = all(D[t][4]=="xG" and D[t][5]=="xGA" for t in (h,a))
    part = any(D[t][4]=="xG" for t in (h,a))
    grade = "B" if full else ("C+" if part else "C")
    sig = 0.12 if full else 0.16 if part else 0.18
    lh,_=apply_modules(mh*ah*da,x); la,_=apply_modules(ma*aa*dh,y)
    v=verdict(mixture(lh,la,sigma=sig,n=1200))
    conf=v["confianza"]
    if grade!="B" and conf=="ALTA": conf="MEDIA"
    rows.append((day,hr,lg,h,a,grade,lh,la,v["1"],v["X"],v["2"],v["resultado"],v["marcador"],conf))
    print(f"{day} {hr} {lg} {h:12} {a:11} [{grade:2}] λ {lh:.2f}-{la:.2f} | {v['1']*100:.0f}/{v['X']*100:.0f}/{v['2']*100:.0f} | {v['resultado']} {v['marcador']} {conf}")
import csv
with open(sys.argv[1],"w",newline="") as f:
    w=csv.writer(f); w.writerow(["dia","hora_utc","liga","local","visitante","grado","lambda_local","lambda_visit","p1","pX","p2","pronostico","marcador","confianza"])
    for r in rows: w.writerow([*r[:6],f"{r[6]:.2f}",f"{r[7]:.2f}",*r[8:]])
