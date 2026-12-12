import sys,re
def parse(path):
    t=[l.strip() for l in open(path) if l.strip()]
    res={}
    for sec,ncol,keys in (('Rushing',11,('CAR',1,'TD',6)),('Receiving',13,('TGTS',2,'TD',5))):
        i=[k for k,l in enumerate(t) if l==sec][-1]
        j=t.index('Name',i)+1
        names=[]
        while t[j]!='Total': names.append(re.sub(r'\s+(QB|RB|WR|TE|FB)$','',t[j])); j+=1
        j+=1
        while not re.match(r'^[\d,.-]+$',t[j]): j+=1
        vals=[]
        while len(vals)<(len(names)+1)*ncol: vals.append(t[j].replace(',','')); j+=1
        rows=[vals[k*ncol:(k+1)*ncol] for k in range(len(names)+1)]
        res[sec]={n:(float(r[keys[1]]),float(r[keys[3]])) for n,r in zip(names+['TOTAL'],rows)}
    return res
if __name__ == '__main__':
  for p in sys.argv[1:]:
    r=parse(p); print('==',p)
    for s,d in r.items(): print(s,'; '.join(f"{n} {int(a)}/{int(b)}" for n,(a,b) in d.items()))
