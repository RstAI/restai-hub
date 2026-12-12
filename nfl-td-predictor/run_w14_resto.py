# Semana 14 (2026): 11 juegos restantes. Modelo v2.0 en dos versiones:
#   SIN MCP: ESPN team stats (share de acarreos/targets de temporada hasta sem. 13).
#   CON MCP: NFL MCP zona roja por equipo (sem. 1-12), data_w14/mcp_rz.txt.
# Cuotas BetMGM vía RotoWire (12-dic); líneas FanDuel; lesiones NFL.com (reporte final del viernes).
import math, os, re, sys, collections
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
import td_calc as T, espn_team as E

GAMES = [('TB','BAL','1:00',20.5,23.0),('KC','CIN','1:00',25.0,23.5),('HOU','WAS','1:00',23.75,20.75),
         ('ATL','CLE','1:00',16.5,20.0),('DEN','NYJ','1:00',22.5,19.0),('CHI','MIA','1:00',30.0,12.5),
         ('IND','PHI','1:00',19.5,23.0),('TEN','DET','1:00',23.0,32.5),('NYG','SEA','4:25',16.75,23.75),
         ('BUF','GB','8:20',26.0,23.5),('PIT','JAX','Lun 8:15',17.0,23.5)]
ESPN = {'WAS':'wsh'}
# TDs permitidos (carrera, pase) hasta sem. 12-13; sin dato -> promedio liga (ajuste 1.0)
AR, AP = 11.0, 16.6
ALW = {'ATL':(12,20),'DET':(10,23),'PIT':(6,11),'HOU':(13,13),'DEN':(6,18),'MIA':(9,19),'SEA':(8,11),
       'CHI':(11,15),'JAX':(7,12),'NYG':(10,18),'CLE':(8,16),'CIN':(9,12),'TEN':(18,18),'WAS':(9,21),
       'TB':(8,16),'PHI':(13,16),'BUF':(8,15),'GB':(14,15)}
# OUT / Doubtful (reporte final NFL.com) -> fuera del denominador y del mercado
OUT = {'Quinshon Judkins','Colston Loveland','Dallas Goedert','Kayshon Boutte','Antonio Williams',
       'Luke McCaffrey','Will Mallory','Beaux Collins','Ollie Gordon','Jared Wayne','Skyy Moore','Rashod Bateman'}
QUES = {"D'Andre Swift",'Jahmyr Gibbs','Kyle Pitts','Josh Jacobs','Chris Godwin','Tank Dell','Seth McGowan',
        'Tank Bigsby','Tyrone Tracy','Malik Willis','Isiah Pacheco'}
NODATA_ESPN = {'NYG'}  # ESPN devolvió una tabla de carrera corrupta para NYG -> NO DISPONIBLE

def norm(n): return re.sub(r"\s+(Jr\.|Sr\.|II|III|IV)$", '', n.strip()).replace('.', '').lower()

def mcp_load():
    R, Tg = collections.defaultdict(dict), collections.defaultdict(dict)
    for l in open(os.path.join(D, 'data_w14/mcp_rz.txt')):
        if l.startswith('#') or not l.strip(): continue
        tm, kind, rest = l.split(' ', 2)
        for it in rest.split(';'):
            name, n = it.strip().rsplit(' ', 1)
            d = (R if kind == 'R' else Tg)[tm]; d[name] = d.get(name, 0) + int(n)
    return R, Tg
def mcp_match(full, d):
    first, last = full.split(' ')[0], ' '.join(full.split(' ')[1:])
    last = norm(last); tot = 0
    for k, v in d.items():
        pre, ln = k.split('.', 1)
        if norm(ln) == last and first.lower().startswith(pre.lower()): tot += v
    return tot
def espn_match(full, d):
    return next((v for k, v in d.items() if norm(k) == norm(full)), None)

MR, MT = mcp_load()
odds = collections.defaultdict(list)
for l in open(os.path.join(D, 'data_w14/odds_betmgm_rotowire.tsv')):
    tm, op, n, o = l.rstrip('\n').split('\t'); o = int(o)
    if o <= 700 and n not in OUT: odds[tm].append((n, o))

am = lambda d: f"+{round((d-1)*100)}" if d >= 2 else f"-{round(100/(d-1))}"
def evaluate(tm, op, tt, v):
    es = E.parse(os.path.join(D, f"data_w14/espn/{ESPN.get(tm, tm.lower())}.txt"))
    rush, rec = es['Rushing'], es['Receiving']
    rtd, ptd = rush['TOTAL'][1], rec['TOTAL'][1]; rr = rtd / (rtd + ptd)
    if v == 0:
        car = {k: a for k, (a, b) in rush.items() if k != 'TOTAL'}; tgt = {k: a for k, (a, b) in rec.items() if k != 'TOTAL'}
        cden = sum(a for k, a in car.items() if norm(k) not in {norm(x) for x in OUT})
        tden = sum(a for k, a in tgt.items() if norm(k) not in {norm(x) for x in OUT})
    else:
        cden = sum(n for k, n in MR[tm].items()) - sum(mcp_match(x, MR[tm]) for x in OUT)
        tden = sum(n for k, n in MT[tm].items()) - sum(mcp_match(x, MT[tm]) for x in OUT)
    a_r = T.clamp(1 + .5*(ALW.get(op, (AR, AP))[0]/AR - 1), .75, 1.3)
    a_p = T.clamp(1 + .5*(ALW.get(op, (AR, AP))[1]/AP - 1), .75, 1.3)
    td = tt * T.TD_PER_POINT; out = []
    for n, o in odds[tm]:
        tds = (espn_match(n, rush) or (0, 0))[1] + (espn_match(n, rec) or (0, 0))[1]
        if v == 0:
            if tm in NODATA_ESPN: c = None
            else: c = (espn_match(n, rush) or (0, 0))[0]
            t = (espn_match(n, rec) or (0, 0))[0]
            if c is None: out.append((n, o, None, 'NO DISPONIBLE (ESPN)')); continue
            sr = T.shrink(c/cden, 40, .20, 15) if c else 0; sc = T.shrink(t/tden, 40, .10, 20) if t else 0
        else:
            c, t = mcp_match(n, MR[tm]), mcp_match(n, MT[tm])
            sr = T.shrink(c/cden, cden, .20, 15) if c else 0; sc = T.shrink(t/tden, tden, .10, 20) if t else 0
        lam = td*rr*sr*a_r + td*(1-rr)*sc*a_p
        lam = .70*lam + .30*tds/12
        pm = 1 - math.exp(-lam); pf = .5*pm + .5*T.default_devig(o)
        dec = T.american_to_decimal(o); ev = pf*(dec-1) - (1-pf); th = T.min_ev(o)
        k = max(0, (pf*dec-1)/(dec-1)); st = min(.25 if o > 600 else 1, .25*k*100)
        out.append((n, o, (pm, pf, ev, th, am((1+th)/pf), st), 'Q' if n in QUES else ''))
    return out

if __name__ == '__main__':
    for v, label in ((0, 'SIN MCP (ESPN)'), (1, 'CON MCP (zona roja)')):
        print('=====', label)
        for a, h, hr, ta, th_ in GAMES:
            g = f"{a}@{h}"; rows = []
            for tm, op, tt in ((a, h, ta), (h, a, th_)):
                for n, o, r, nota in evaluate(tm, op, tt, v): rows.append((tm, n, o, r, nota))
            rows = sorted([x for x in rows if x[3]], key=lambda x: -x[3][2])
            sel = [x for x in rows if x[3][2] >= -.05][:2]
            if not sel: print(f"{g:8} {hr:8} NO BET"); continue
            for tm, n, o, r, nota in sel:
                tag = "VALOR %.2fu" % r[5] if r[2] >= r[3] else ""
                print(f"{g:8} {hr:8} {n:24} {tm:3} {o:+5d} EV={r[2]:+.1%} min={r[4]:>5} {tag:11} {nota}")
