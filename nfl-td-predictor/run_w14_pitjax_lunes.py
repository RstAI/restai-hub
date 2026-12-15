# Semana 14 — PIT @ JAX (lunes 14-dic, 8:15 PM ET). Re-corrida SIN NFL MCP con inactivos oficiales y cuotas BetMGM
# de las 7:52 PM ET (research_notes/Modelo PIT JAX lunes sin MCP/). Modelo v2.0, §9: 1 jugador por juego.
import os, sys, collections
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import run_w14_actualizado as A
R = A.R
R.GAMES = [('PIT','JAX','Lun 8:15',15.75,21.25)]   # JAX -5.5, total 37.0
R.OUT = R.OUT | {'Chris Rodriguez','Eli Heidenreich','Kaden Wetjen','CJ Williams','Parker Washington'}
R.QUES = set()   # Dowdle, Tuten y Dobbins activos
R.odds = collections.defaultdict(list)
for l in open(os.path.join(D, 'research_notes/Modelo PIT JAX lunes sin MCP/odds_pit_jax.tsv')):
    if not l.strip(): continue
    tm, op, n, o = l.rstrip('\n').split('\t'); o = int(o)
    if o <= 700 and n not in R.OUT: R.odds[tm].append((n, o))
if __name__ == '__main__':
    rows = []
    for tm, op, tt in (('PIT','JAX',15.75), ('JAX','PIT',21.25)):
        for n, o, r, nota in R.evaluate(tm, op, tt, 0):
            if r: rows.append((tm, n, o, r))
            else: print('NO DISPONIBLE:', n, nota)
    rows.sort(key=lambda x: -x[3][2])
    for tm, n, o, r in rows:
        tag = "VALOR %.2fu" % r[5] if r[2] >= r[3] else ("lista" if r[2] >= -.05 else "")
        print(f"{n:22} {tm:3} {o:+5d} Pm={r[0]:.1%} Pf={r[1]:.1%} EV={r[2]:+.1%} min={r[4]:>5} {tag}")
