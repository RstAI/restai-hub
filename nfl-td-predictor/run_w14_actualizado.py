# Semana 14 (2026) — RE-CORRIDA con bajas, noticias y cuotas actualizadas (sábado 12-dic, ~21:50 ET).
# Fuentes de la actualización: research_notes/Modelo semana 14 con bajas actualizadas/
#   - Reporte final del viernes NFL.com + cambios del sábado (RotoWire, CBS, ESPN).
#   - Cuotas BetMGM anytime TD vía RotoWire (13-dic 02:49 UTC) y líneas BetMGM.
# Mismo modelo v2.0 y mismo formato (§9): 1 jugador por juego, el de mayor EV.
# Cambios respecto a la corrida anterior:
#   - OUT/Doubtful e IR fuera del mercado y del denominador de shares (los IR antes contaban en el denominador).
#   - Totales implícitos de equipo con las líneas nuevas.
#   - Cuotas nuevas; mercados retirados (McGowan, P. Washington, M. Willis, Aiyuk, Wease) quedan fuera.
import math, os, sys, collections
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import td_calc as T
import run_w14_resto as R

NEW_ODDS = os.path.join(D, 'research_notes/Modelo semana 14 con bajas actualizadas/odds_betmgm_actualizadas.tsv')

# --- líneas BetMGM actualizadas (total implícito visitante, local)
R.GAMES = [('TB','BAL','1:00',20.5,23.0),('KC','CIN','1:00',25.5,23.0),('HOU','WAS','1:00',24.0,21.0),
           ('ATL','CLE','1:00',16.5,19.5),('DEN','NYJ','1:00',23.25,20.25),('CHI','MIA','1:00',28.5,11.5),
           ('IND','PHI','1:00',20.0,22.5),('TEN','DET','1:00',22.25,31.75),('NYG','SEA','4:25',15.5,24.5),
           ('BUF','GB','8:20',26.75,24.25),('PIT','JAX','Lun 8:15',15.5,22.0)]

# --- OUT / Doubtful (viernes final + sábado)
OUT_SEMANA = {'Quinshon Judkins','Kayshon Boutte','Beaux Collins','Luke McCaffrey','Antonio Williams',
              'Rashod Bateman',          # Doubtful
              'Seth McGowan',            # bajado a OUT el sábado
              'Malik Willis',            # no activado de IR; McCord titular
              'Ollie Gordon',            # Doubtful
              'Colston Loveland','Hayden Large','Dallas Goedert','Will Mallory','Jared Wayne',
              'Skyy Moore','Parker Washington','Jaxson Dart','Brandon Aiyuk','Theo Wease'}
# --- IR / PUP / cortados con estadísticas de temporada en su equipo (salen del denominador)
IR = {'Lamar Jackson','Michael Penix','Deshaun Watson','David Montgomery','Kenny Gainwell','Brian Robinson',
      'Terry McLaurin','Jaylin Noel','Jalen Royals','Erick All',"De'Von Achane",'Seydou Traore','Cole Turner',
      'Malik Washington','Alec Pierce','Mo Alie-Cox','Dontayvion Wicks','Jalen Hurts','Tyjae Spears',
      'Chimere Dike',"Wan'Dale Robinson",'Jaren Kanak','Caleb Lohner','Arian Smith','Chip Trayanum','Cole Kmet',
      'Drew Lock','Jadarian Price','Jayden Reed','Joshua Palmer','Aaron Rodgers'}
R.OUT = OUT_SEMANA | IR
R.QUES = {"D'Andre Swift",'Jahmyr Gibbs','Isiah Pacheco','DeAndre Carter','Tank Bigsby','Drew Ogletree',
          'Tyrone Tracy','Josh Jacobs','Chris Godwin','Tank Dell','Kyle Pitts','Bhayshul Tuten','Rico Dowdle'}

R.odds = collections.defaultdict(list)
NEWO = {}
for l in open(NEW_ODDS):
    if not l.strip(): continue
    tm, op, n, o = l.rstrip('\n').split('\t'); o = int(o); NEWO[n] = o
    if o <= 700 and n not in R.OUT: R.odds[tm].append((n, o))

# --- juegos NO@CAR, LAC@LV, LAR@SF: mismas cuentas de run_w14_dom.py con líneas/cuotas/estatus nuevos
src = open(os.path.join(D, 'run_w14_dom.py')).read().split('for v,label')[0]
DOM = {'__file__': os.path.join(D, 'run_w14_dom.py')}; exec(src, DOM)
DOM['TT'].update({'LV':23.25,'LAC':20.25,'LAR':20.5,'SF':26.0,'NO':20.0,'CAR':25.5})
NOTA_DOM = {'Darren Waller':'Q (DNP toda la semana)','Brock Bowers':'Q','Mike Evans':'Q (probable)',
            'Deebo Samuel':'Q (probable)','Kyren Williams':'sin designación; CBS pone a Corum de titular',
            'Alvin Kamara':'sin designación; 3º en depth chart RB'}
P = [(n, tm, NEWO.get(n, o), e, m, tds, NOTA_DOM.get(n, '')) for n, tm, o, e, m, tds, nota in DOM['P']]

am = R.am
def calc(o, lam):
    pm = 1 - math.exp(-lam); pf = .5*pm + .5*T.default_devig(o)
    dec = T.american_to_decimal(o); ev = pf*(dec-1) - (1-pf); th = T.min_ev(o)
    k = max(0, (pf*dec-1)/(dec-1)); st = min(.25 if o > 600 else 1, .25*k*100)
    return (pm, pf, ev, th, am((1+th)/pf), st)

def juegos(v):
    out = []
    for g, hr in (('NO@CAR','1:00'),('LAC@LV','4:05'),('LAR@SF','4:25')):
        rows = []
        for n, tm, o, e, m, tds, nota in P:
            if DOM['GAME'][tm][0] != g or o > 700: continue
            lam = .70*DOM['run'](n, tm, o, (e, m)[v], v) + .30*tds/12
            rows.append((tm, n, o, calc(o, lam), nota))
        out.append((g, hr, rows))
    for a, h, hr, ta, th_ in R.GAMES:
        rows = []
        for tm, op, tt in ((a, h, ta), (h, a, th_)):
            for n, o, r, nota in R.evaluate(tm, op, tt, v):
                if r: rows.append((tm, n, o, r, nota))
        out.append((f"{a}@{h}", hr, rows))
    order = {'1:00':0,'4:05':1,'4:25':2,'8:20':3,'Lun 8:15':4}
    return sorted(out, key=lambda x: order[x[1]])

if __name__ == '__main__':
    for v, label in ((0, 'SIN MCP (ESPN)'), (1, 'CON MCP (zona roja)')):
        print('=====', label); tot = 0
        for g, hr, rows in juegos(v):
            rows = sorted(rows, key=lambda x: -x[3][2])
            sel = [x for x in rows if x[3][2] >= -.05][:1]
            if not sel: print(f"{g:8} {hr:8} NO BET"); continue
            tm, n, o, r, nota = sel[0]
            ok = r[2] >= r[3]; tot += r[5] if ok else 0
            tag = "VALOR %.2fu" % r[5] if ok else ""
            print(f"{g:8} {hr:8} {n:24} {tm:3} {o:+5d} EV={r[2]:+.1%} min={r[4]:>5} {tag:11} {nota}")
        print(f"TOTAL stake: {tot:.2f}u")
