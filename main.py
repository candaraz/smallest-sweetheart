import json,os,re
M=dict(happy='yay',sad='sorry',tired='rest',anxious='breathe',angry='vent',excited='woohoo',lonely='company',bored='game')
W=lambda t:re.findall(r'[^\W_]+',t)
N=lambda t:[w for w in W(t)if w[0].isupper()and w!='I']
f=[x for x in os.listdir('/input')if x.endswith('.in')][0]
d=json.load(open('/input/'+f))
m={w.lower()for w in W(d['message'])if len(w)>2}
r=[]
for h in d['history']:
 if h[:6]=='user: ':
  t=h[6:]
  if m&{w.lower()for w in W(t)}:r+=N(t)
r=list(dict.fromkeys(r))
s=d['name']+', '+M[d['mood']]+', tell me more'+(' about '+' and '.join(r)if r else '')
c=[h[11:]for h in d['history']if h[:11]=='companion: ']
if c and[w.lower()for w in W(s)]==[w.lower()for w in W(c[-1])]:s+=' truly'
n=N(d['message'])
o=json.dumps({'reply':s,'remember':n[:9]+[' '.join(n[9:])]if len(n)>10 else n})
open('/output/'+f[:-3]+'.out','w').write(o+'\n')
