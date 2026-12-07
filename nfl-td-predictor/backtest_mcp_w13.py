# Backtest semana 13 (2026) con NFL MCP como fuente principal (RZ hasta semana 12). Modelo v2.0.
import math,sys
sys.path.insert(0, __import__('os').path.dirname(__file__))
import td_calc as T
ALW={'SF':(5,18),'NYG':(10,18),'CHI':(11,15),'JAX':(7,12),'ATL':(12,20),'DET':(10,23),'PIT':(6,11),'HOU':(13,13),'DEN':(6,18),'MIA':(9,19),'SEA':(8,11),'DAL':(16,24),'MIN':(8,9),'CAR':(18,15),'CLE':(8,16),'CIN':(9,12),'TEN':(18,18),'WAS':(9,21),'TB':(8,16),'LAC':(16,18),'NO':(14,16),'GB':(14,15),'ARI':(14,25),'PHI':(13,16),'NE':(11,17),'BUF':(8,15)}
ar=sum(v[0] for v in ALW.values())/len(ALW); ap=sum(v[1] for v in ALW.values())/len(ALW)
RR={'SF':.39,'NYG':.42,'CHI':.59,'JAX':.37,'ATL':.52,'DET':.45,'PIT':.19,'HOU':.20,'DEN':.50,'MIA':.50,'SEA':.30,'DAL':.39,'MIN':.39,'CAR':.41,'CLE':.47,'CIN':.19,'TEN':.48,'WAS':.35,'TB':.61,'LAC':.47,'NO':.32,'GB':.18,'ARI':.20,'PHI':.43,'NE':.32,'BUF':.61}
# juego, hora, equipo, rival, total_implicito(MCP), jugador, cuota, car, car_eq, tgt, tgt_eq, TDs, anotó
P=[
('DET@ATL','1:00','DET','ATL',26.5,'Jahmyr Gibbs',-350,55,59,9,63,15,1),
('DET@ATL','1:00','DET','ATL',26.5,'Amon-Ra St. Brown',-150,0,59,19,63,8,0),
('DET@ATL','1:00','DET','ATL',26.5,'Jameson Williams',145,0,59,10,63,6,0),
('DET@ATL','1:00','DET','ATL',26.5,'Sam LaPorta',185,0,59,13,63,3,0),
('DET@ATL','1:00','ATL','DET',23.0,'Bijan Robinson',-235,32,34,5,49,7,0),
('DET@ATL','1:00','ATL','DET',23.0,'Drake London',115,0,34,6,49,1,1),
('DET@ATL','1:00','ATL','DET',23.0,'Kyle Pitts',200,0,34,8,49,4,0),
('JAX@CHI','1:00','CHI','JAX',26.25,"D'Andre Swift",-125,40,63,3,38,11,0),
('JAX@CHI','1:00','CHI','JAX',26.25,'Kyle Monangai',185,15,63,1,38,3,0),
('JAX@CHI','1:00','CHI','JAX',26.25,'Luther Burden',175,3,63,11,38,4,0),
('JAX@CHI','1:00','CHI','JAX',26.25,'Rome Odunze',210,0,63,9,38,1,1),
('JAX@CHI','1:00','JAX','CHI',23.25,'Chris Rodriguez',115,13,21,0,37,4,0),
('JAX@CHI','1:00','JAX','CHI',23.25,'Jakobi Meyers',210,0,21,13,37,2,0),
('SF@NYG','1:00','SF','NYG',27.0,'Christian McCaffrey',-210,31,42,9,42,14,1),
('SF@NYG','1:00','SF','NYG',27.0,'George Kittle',165,0,42,14,42,7,1),
('SF@NYG','1:00','SF','NYG',27.0,'Mike Evans',150,0,42,8,42,4,0),
('SF@NYG','1:00','NYG','SF',20.5,'Devin Singletary',105,3,8,2,45,2,1),
('SF@NYG','1:00','NYG','SF',20.5,'Malik Nabers',185,0,8,13,45,3,0),
('SF@NYG','1:00','NYG','SF',20.5,'Isaiah Likely',220,0,8,13,45,7,1),
('CIN@CLE','1:00','CIN','CLE',26.25,"Ja'Marr Chase",120,0,41,14,49,7,0),
('CIN@CLE','1:00','CIN','CLE',26.25,'Chase Brown',120,15,41,6,49,3,0),
('CIN@CLE','1:00','CIN','CLE',26.25,'Samaje Perine',165,14,41,2,49,3,1),
('CIN@CLE','1:00','CLE','CIN',20.25,'Quinshon Judkins',150,22,40,4,36,4,0),
('WAS@TEN','1:00','WAS','TEN',26.0,'Jacory Croskey-Merritt',-118,9,25,1,40,3,1),
('WAS@TEN','1:00','TEN','WAS',21.5,'Tony Pollard',-125,33,46,0,43,7,0),
('LAC@TB','4:05','TB','LAC',23.0,'Bucky Irving',-200,39,62,8,34,9,1),
('LAC@TB','4:05','TB','LAC',23.0,'Emeka Egbuka',210,0,62,7,34,3,0),
('LAC@TB','4:05','LAC','TB',17.5,'Omarion Hampton',120,23,42,0,35,4,0),
('GB@NO','4:05','GB','NO',25.5,'Josh Jacobs',-145,12,36,5,56,3,0),
('GB@NO','4:05','GB','NO',25.5,'Christian Watson',125,0,36,8,56,8,1),
('GB@NO','4:05','GB','NO',25.5,'Matthew Golden',130,0,36,18,56,5,1),
('GB@NO','4:05','GB','NO',25.5,'Tucker Kraft',210,0,36,10,56,3,0),
('GB@NO','4:05','NO','GB',21.0,'Chris Olave',195,0,45,9,51,2,0),
('PHI@ARI','4:25','PHI','ARI',19.75,'Saquon Barkley',100,13,39,0,22,4,1),
('PHI@ARI','4:25','PHI','ARI',19.75,'Tyler Allgeier',110,16,39,7,22,3,1),
('PHI@ARI','4:25','PHI','ARI',19.75,'DeVonta Smith',165,0,39,3,22,2,1),
('PHI@ARI','4:25','ARI','PHI',16.75,'Trey McBride',200,0,30,21,91,5,1),
('MIA@DEN','4:25','DEN','MIA',27.0,'Jonah Coleman',-185,17,45,1,49,6,1),
('MIA@DEN','4:25','DEN','MIA',27.0,'Courtland Sutton',310,0,45,10,49,2,0),
('MIA@DEN','4:25','MIA','DEN',12.5,'Ollie Gordon',210,27,44,1,30,4,0),
('MIA@DEN','4:25','MIA','DEN',12.5,'Jaylen Waddle',220,0,44,8,30,2,0),
('BUF@NE','4:25','BUF','NE',28.5,'James Cook',-165,40,64,3,53,10,1),
('BUF@NE','4:25','BUF','NE',28.5,'Josh Allen',-150,20,64,0,53,11,0),
('BUF@NE','4:25','BUF','NE',28.5,'Dalton Kincaid',250,0,64,8,53,2,1),
('BUF@NE','4:25','BUF','NE',28.5,'D.J. Moore',175,1,64,9,53,4,0),
('BUF@NE','4:25','NE','BUF',16.0,'Rhamondre Stevenson',-110,12,19,2,48,4,0),
('BUF@NE','4:25','NE','BUF',16.0,'Hunter Henry',450,0,19,6,48,2,1),
('CAR@MIN','1:00','MIN','CAR',24.5,'Justin Jefferson',-105,0,28,11,35,4,1),
('CAR@MIN','1:00','MIN','CAR',24.5,'Aaron Jones',115,17,28,5,35,4,1),
('CAR@MIN','1:00','MIN','CAR',24.5,'Jordan Mason',155,7,28,1,35,1,1),
('CAR@MIN','1:00','MIN','CAR',24.5,'T.J. Hockenson',195,0,28,9,35,3,0),
('CAR@MIN','1:00','CAR','MIN',19.0,'Chuba Hubbard',-118,36,45,5,63,11,0),
('CAR@MIN','1:00','CAR','MIN',19.0,'Tetairoa McMillan',230,0,45,13,63,4,1),
('HOU@PIT','8:20','PIT','HOU',18.5,'Jaylen Warren',130,11,28,6,59,3,None),
('HOU@PIT','8:20','PIT','HOU',18.5,'DK Metcalf',360,0,28,6,59,2,None),
('HOU@PIT','8:20','PIT','HOU',18.5,'Pat Freiermuth',575,1,28,7,59,6,None),
('HOU@PIT','8:20','HOU','PIT',23.0,'Nico Collins',210,0,34,7,49,6,None),
('HOU@PIT','8:20','HOU','PIT',23.0,'Woody Marks',310,19,34,4,49,2,None),
('HOU@PIT','8:20','HOU','PIT',23.0,'Dalton Schultz',390,0,34,6,49,1,None),
('DAL@SEA','Lun 8:15','SEA','DAL',28.25,'Jaxon Smith-Njigba',-185,0,40,13,45,10,None),
('DAL@SEA','Lun 8:15','SEA','DAL',28.25,'AJ Barner',175,3,40,10,45,3,None),
('DAL@SEA','Lun 8:15','SEA','DAL',28.25,'Cooper Kupp',280,0,40,5,45,3,None),
('DAL@SEA','Lun 8:15','DAL','SEA',22.25,'Javonte Williams',-145,45,58,6,71,12,None),
('DAL@SEA','Lun 8:15','DAL','SEA',22.25,'CeeDee Lamb',120,0,58,25,71,9,None),
('DAL@SEA','Lun 8:15','DAL','SEA',22.25,'George Pickens',165,0,58,13,71,6,None),
]
def am(d): return f"+{round((d-1)*100)}" if d>=2 else f"-{round(100/(d-1))}"
rows=[]
for g,h,tm,op,tt,n,o,c,ce,t,te,tds,hit in P:
    sr=T.shrink(c/ce,ce,0.20,15) if c else c/ce
    sc=T.shrink(t/te,te,0.10,20) if t else 0
    ar_=T.clamp(1+0.5*(ALW[op][0]/ar-1),.75,1.3); ap_=T.clamp(1+0.5*(ALW[op][1]/ap-1),.75,1.3)
    tdt=tt*T.TD_PER_POINT; rr=RR[tm]
    lam=tdt*rr*sr*ar_+tdt*(1-rr)*sc*ap_
    wgt=0.30*min(1,11/10); lam=(1-wgt)*lam+wgt*tds/11
    pm=1-math.exp(-lam); pk=T.default_devig(o); pf=.5*pm+.5*pk
    dec=T.american_to_decimal(o); ev=pf*(dec-1)-(1-pf); th=T.min_ev(o)
    rows.append((g,h,n,tm,op,o,pm,pf,ev,th,am((1+th)/pf),hit))
from itertools import groupby
order=[]
for r in rows:
    if r[0] not in order: order.append(r[0])
for g in order:
    rs=sorted([r for r in rows if r[0]==g],key=lambda r:-r[8])
    for r in rs: print(f"{r[0]:8} {r[2]:24} {r[5]:+5d} Pm={r[6]:.1%} Pf={r[7]:.1%} EV={r[8]:+.1%} th={r[9]:.0%} min={r[10]:>5} hit={r[11]}")
    print()
