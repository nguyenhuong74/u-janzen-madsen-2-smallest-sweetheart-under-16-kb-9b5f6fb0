import json,glob,os,re
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda s:[w for w in W(s) if w[0].isupper() and w!='I']
p=sorted(glob.glob('/input/*.in'))[0]
d=json.load(open(p,encoding='utf-8'))
a=d['name'];s=d['message'];h=d['history']
m=dict(zip('happy sad tired anxious angry excited lonely bored'.split(),'yay sorry rest breathe vent thrilling company game'.split()))[d['mood']]
q={w.lower() for w in W(s) if len(w)>2}
r=[]
for x in h:
 if x[:6]=='user: ':
  t=x[6:]
  if q&{w.lower() for w in W(t) if len(w)>2}:
   for n in N(t):
    if n not in r and n not in W(a):r.append(n)
y=f"{a}, {m}! i hear you"+(' '+', '.join(r) if r else '')
if len(y)>400:y=f"{a} {m} {','.join(r)}".strip()
c=[x[11:] for x in h if x[:11]=='companion: ']
if c and [w.lower() for w in W(y)]==[w.lower() for w in W(c[-1])]:
 y+=' truly'
 if len(y)>400:y=f"{a} {m} {','.join(r)} truly".strip()
e=[]
for n in sorted(set(N(s)),key=lambda n:(-len(n),n)):
 for i,u in enumerate(e):
  if len(u)+1+len(n)<=100:e[i]=u+' '+n;break
 else:e.append(n)
os.makedirs('/output',exist_ok=True)
open('/output/'+os.path.basename(p)[:-3]+'.out','w',encoding='utf-8').write(json.dumps({'reply':y,'remember':e},ensure_ascii=False)+'\n')
