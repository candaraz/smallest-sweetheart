import json,os,re
f=[x for x in os.listdir('/input')if x.endswith('.in')][0]
d=json.load(open('/input/'+f,encoding='utf-8'))
W=lambda s:re.findall(r'[^\W_]+',s)
def N(s):return[w for w in W(s)if w[0].isupper()and w!='I']
M=dict(happy='yay',sad='sorry',tired='rest',anxious='breathe',angry='vent',excited='woohoo',lonely='company',bored='game')
q={w.lower()for w in W(d['message'])if len(w)>2}
b=[]
for h in d['history']:
 if h.startswith('user: '):
  t=h[6:]
  if q&{w.lower()for w in W(t)if len(w)>2}:
   for n in N(t):
    if n not in b:b.append(n)
r=d['name']+', '+M[d['mood']]+', tell me more'
if b:r+=' about '+' and '.join(b)
c=[h[11:]for h in d['history']if h.startswith('companion: ')]
if c and[w.lower()for w in W(r)]==[w.lower()for w in W(c[-1])]:r+=' truly'
e=N(d['message'])
e=e[:9]+[' '.join(e[9:])]if len(e)>10 else e
open('/output/'+f[:-3]+'.out','w',encoding='utf-8').write(json.dumps({'reply':r,'remember':e},ensure_ascii=False)+'\n')
