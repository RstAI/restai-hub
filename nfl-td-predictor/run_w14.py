# Semana 14 (2026) — modelo v2.0 CON NFL MCP. Zona roja por equipo (team=MIN/NE), semanas 1-12;
# Maye OUT: sus 6 acarreos RZ se quitan del total de NE.
# Cuotas: BetMGM. Líneas: Covers/DeFi Rate. Lesiones: NFL.com (MCP no disponible en esta sesión).
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import td_calc as T
AR, AP = 11.0, 16.6  # promedio liga de TDs permitidos (carrera, pase), semana 13
ALW = {'NE': (12, 19), 'MIN': (8, 11)}
RR = {'NE': .30, 'MIN': .38}
G = 12
# juego, hora, equipo, rival, total implícito, jugador, cuota, car, car_eq, tgt, tgt_eq, TDs
P = [
('MIN@NE','Jue 8:15','MIN','NE',22.5,'Justin Jefferson',135,0,33,14,52,5),
('MIN@NE','Jue 8:15','MIN','NE',22.5,'Aaron Jones',145,19,33,8,52,5),
('MIN@NE','Jue 8:15','MIN','NE',22.5,'Jordan Mason',165,13,33,1,52,2),
('MIN@NE','Jue 8:15','MIN','NE',22.5,'T.J. Hockenson',230,0,33,12,52,3),
('MIN@NE','Jue 8:15','MIN','NE',22.5,'Jordan Addison',290,0,33,3,52,1),
('MIN@NE','Jue 8:15','NE','MIN',17.0,'Rhamondre Stevenson',105,22,32,5,49,4),
('MIN@NE','Jue 8:15','NE','MIN',17.0,'Hunter Henry',400,0,32,7,49,3),
('MIN@NE','Jue 8:15','NE','MIN',17.0,'DeMario Douglas',450,0,32,4,49,4),
('MIN@NE','Jue 8:15','NE','MIN',17.0,'Eli Raridon',475,0,32,7,49,3),
('MIN@NE','Jue 8:15','NE','MIN',17.0,'Romeo Doubs',500,0,32,6,49,3),
('MIN@NE','Jue 8:15','NE','MIN',17.0,'Mack Hollins',500,0,32,8,49,1),
]
am = lambda d: f"+{round((d-1)*100)}" if d >= 2 else f"-{round(100/(d-1))}"
for g,h,tm,op,tt,n,o,c,ce,t,te,tds in P:
    sr = T.shrink(c/ce, ce, .20, 15) if c else 0
    sc = T.shrink(t/te, te, .10, 20) if t else 0
    a_r = T.clamp(1+.5*(ALW[op][0]/AR-1), .75, 1.3); a_p = T.clamp(1+.5*(ALW[op][1]/AP-1), .75, 1.3)
    td = tt*T.TD_PER_POINT
    lam = td*RR[tm]*sr*a_r + td*(1-RR[tm])*sc*a_p
    w = .30*min(1, G/10); lam = (1-w)*lam + w*tds/G
    pm = 1-math.exp(-lam); pf = .5*pm + .5*T.default_devig(o)
    dec = T.american_to_decimal(o); ev = pf*(dec-1)-(1-pf); th = T.min_ev(o)
    k = max(0, (pf*dec-1)/(dec-1)); st = min(.25 if o > 600 else 1, .25*k*100)
    v = "VALOR %.2fu" % st if ev >= th else "lista" if ev >= -.05 else ""
    print(f"{n:22} {o:+5d} Pm={pm:.1%} Pf={pf:.1%} EV={ev:+.1%} min={am((1+th)/pf):>5} {v}")
