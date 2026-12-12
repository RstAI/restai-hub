# Semana 14 (2026), juegos con cuotas ya publicadas (11-dic): NO@CAR, LAC@LV, LAR@SF. Modelo v2.0.
# Dos versiones: SIN MCP (ESPN, share de temporada hasta sem. 13) y CON MCP (zona roja por equipo, sem. 1-12).
# Cuotas BetMGM 11-dic; líneas FanDuel; lesiones NFL.com (reporte del jueves).
# Fuera del denominador: Shough (DNP; Rattler QB), Vidal y Wease (DNP), Nacua y Adams (fuera del mercado BetMGM).
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import td_calc as T
AR, AP = 11.0, 16.6
ALW = {'CAR':(19,17),'NO':(14,19),'LV':(16,24),'LAC':(17,19),'SF':(6,20),'LAR':(5,12)}
RR = {'CAR':14/36,'NO':8/27,'LV':6/30,'LAC':8/17,'SF':16/45,'LAR':14/34}
TT = {'CAR':25.5,'NO':20.0,'LV':23.5,'LAC':20.0,'SF':26.0,'LAR':21.5}
OPP = {'CAR':'NO','NO':'CAR','LV':'LAC','LAC':'LV','SF':'LAR','LAR':'SF'}
GAME = {'CAR':('NO@CAR','1:00'),'NO':('NO@CAR','1:00'),'LV':('LAC@LV','4:05'),'LAC':('LAC@LV','4:05'),'SF':('LAR@SF','4:25'),'LAR':('LAR@SF','4:25')}
# denominadores (car, tgt): ESPN temporada / MCP zona roja
DEN = {'CAR':((296,406),(60,66)),'NO':((268,427),(48,60)),'LV':((303,390),(53,59)),
       'LAC':((293,298),(48,35)),'SF':((342,350),(65,64)),'LAR':((355,263),(60,38))}
# jugador, equipo, cuota, (car,tgt) ESPN, (car,tgt) MCP RZ, TDs temporada, nota
P = [
('Chuba Hubbard','CAR',-190,(224,48),(45,7),14,''),
('Tetairoa McMillan','CAR',135,(0,104),(0,16),5,''),
('Jalen Coker','CAR',195,(2,71),(0,12),4,''),
('Darren Waller','CAR',290,(0,47),(0,8),5,'limitado'),
('Tommy Tremble','CAR',380,(0,42),(0,10),3,'limitado'),
('Travis Etienne','NO',160,(84,25),(17,3),0,''),
('Chris Olave','NO',195,(0,120),(0,10),2,''),
('Audric Estime','NO',320,(47,2),(6,0),1,''),
('Jordyn Tyson','NO',320,(1,28),(0,3),0,''),
('Devaughn Vele','NO',360,(0,72),(0,14),5,''),
('Juwan Johnson','NO',525,(0,47),(0,10),4,''),
('Alvin Kamara','NO',575,(51,40),(9,6),6,''),
('Noah Fant','NO',600,(0,32),(0,8),4,''),
('Ashton Jeanty','LV',-111,(149,70),(27,12),5,''),
('Brock Bowers','LV',135,(1,70),(0,12),6,'limitado'),
('Tre Tucker','LV',325,(2,71),(0,7),4,''),
('Michael Mayer','LV',340,(1,58),(0,3),2,''),
('Omarion Hampton','LAC',110,(176,18),(33,0),5,''),
('Ladd McConkey','LAC',220,(0,49),(0,5),3,''),
('David Njoku','LAC',310,(0,18),(0,5),0,'limitado'),
("Tre' Harris",'LAC',360,(0,56),(0,5),0,'limitado'),
('Quentin Johnston','LAC',390,(4,39),(0,1),1,''),
('Keaton Mitchell','LAC',390,(52,27),(5,3),1,''),
('Christian McCaffrey','SF',-175,(155,66),(37,14),16,''),
('George Kittle','SF',120,(0,77),(0,18),9,''),
('Mike Evans','SF',145,(0,60),(0,12),4,'DNP jueves'),
('Deebo Samuel','SF',195,(19,35),(2,7),5,'limitado'),
('Keenan Allen','SF',250,(0,21),(0,1),1,''),
('Blake Corum','LAR',-130,(154,27),(23,4),7,''),
('Kyren Williams','LAR',190,(155,59),(29,8),8,'limitado'),
('Colby Parkinson','LAR',270,(0,31),(0,8),1,''),
('Tyler Higbee','LAR',390,(0,49),(0,5),2,''),
]
am = lambda d: f"+{round((d-1)*100)}" if d >= 2 else f"-{round(100/(d-1))}"
def run(n,tm,o,use,v):
    c,t = use; ce,te = DEN[tm][v]
    n_eff = 40 if v == 0 else None
    sr = T.shrink(c/ce, n_eff or ce, .20, 15) if c else 0
    sc = T.shrink(t/te, n_eff or te, .10, 20) if t else 0
    op = OPP[tm]
    a_r = T.clamp(1+.5*(ALW[op][0]/AR-1), .75, 1.3); a_p = T.clamp(1+.5*(ALW[op][1]/AP-1), .75, 1.3)
    td = TT[tm]*T.TD_PER_POINT
    return td*RR[tm]*sr*a_r + td*(1-RR[tm])*sc*a_p
for v,label in ((0,'SIN MCP (ESPN)'),(1,'CON MCP (zona roja)')):
    print('=====', label)
    rows = []
    for n,tm,o,e,m,tds,nota in P:
        lam = run(n,tm,o,(e,m)[v],v)
        w = .30; lam = (1-w)*lam + w*tds/12
        pm = 1-math.exp(-lam); pf = .5*pm + .5*T.default_devig(o)
        dec = T.american_to_decimal(o); ev = pf*(dec-1)-(1-pf); th = T.min_ev(o)
        k = max(0,(pf*dec-1)/(dec-1)); st = min(.25 if o > 600 else 1, .25*k*100)
        rows.append((GAME[tm],n,tm,o,pm,pf,ev,th,am((1+th)/pf),st,nota))
    for g in ('NO@CAR','LAC@LV','LAR@SF'):
        sel = [r for r in sorted([r for r in rows if r[0][0]==g], key=lambda r:-r[6]) if r[6] >= -.05][:1]  # §9: 1 jugador por juego
        if not sel: print(f"{g:7} NO BET")
        for r in sel:
            tag = "VALOR %.2fu" % r[9] if r[6] >= r[7] else "lista" if r[6] >= -.05 else ""
            print(f"{g:7} {r[1]:20} {r[3]:+5d} Pm={r[4]:.1%} Pf={r[5]:.1%} EV={r[6]:+.1%} min={r[8]:>5} {tag:11} {r[10]}")
