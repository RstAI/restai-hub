# Semana 14 (2026) — modelo v2.0 SIN NFL MCP.
# Uso: ESPN team stats (temporada completa hasta semana 13): share de acarreos y de targets totales
# (proxy: no hay datos públicos gratuitos de zona roja). TDs: ESPN. Cuotas: BetMGM (9-dic).
# Línea: Covers/DeFi Rate (MIN -5.5, total 39.5). Lesiones: NFL.com reg14 (Maye OUT -> se quitan sus acarreos).
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import td_calc as T
AR, AP = 11.0, 16.6
ALW = {'NE': (12, 19), 'MIN': (8, 11)}
RR = {'NE': 10/33, 'MIN': 8/21}
G = 12
# jugador, equipo, rival, total implícito, cuota, car, car_eq, tgt, tgt_eq, TDs temporada
P = [
('Justin Jefferson','MIN','NE',22.5,135,2,322,105,348,5),
('Aaron Jones','MIN','NE',22.5,145,154,322,29,348,6),
('Jordan Mason','MIN','NE',22.5,165,97,322,5,348,3),
('T.J. Hockenson','MIN','NE',22.5,230,0,322,61,348,4),
('Jordan Addison','MIN','NE',22.5,290,2,322,40,348,1),
('Rhamondre Stevenson','NE','MIN',17.0,105,143,292,42,335,7),
('Hunter Henry','NE','MIN',17.0,400,0,292,47,335,3),
('DeMario Douglas','NE','MIN',17.0,450,0,292,59,335,4),
('Eli Raridon','NE','MIN',17.0,475,0,292,33,335,3),
('Romeo Doubs','NE','MIN',17.0,500,0,292,26,335,3),
('Mack Hollins','NE','MIN',17.0,500,0,292,40,335,2),
]
am = lambda d: f"+{round((d-1)*100)}" if d >= 2 else f"-{round(100/(d-1))}"
for n,tm,op,tt,o,c,ce,t,te,tds in P:
    sr = T.shrink(c/ce, 40, .20, 15); sc = T.shrink(t/te, 40, .10, 20)
    a_r = T.clamp(1+.5*(ALW[op][0]/AR-1), .75, 1.3); a_p = T.clamp(1+.5*(ALW[op][1]/AP-1), .75, 1.3)
    td = tt*T.TD_PER_POINT
    lam = td*RR[tm]*sr*a_r + td*(1-RR[tm])*sc*a_p
    w = .30*min(1, G/10); lam = (1-w)*lam + w*tds/G
    pm = 1-math.exp(-lam); pf = .5*pm + .5*T.default_devig(o)
    dec = T.american_to_decimal(o); ev = pf*(dec-1)-(1-pf); th = T.min_ev(o)
    k = max(0, (pf*dec-1)/(dec-1)); st = min(.25 if o > 600 else 1, .25*k*100)
    v = "VALOR %.2fu" % st if ev >= th else "lista" if ev >= -.05 else ""
    print(f"{n:22} {o:+5d} Pm={pm:.1%} Pf={pf:.1%} EV={ev:+.1%} min={am((1+th)/pf):>5} {v}")
