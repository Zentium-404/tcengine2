import json, os, sys
from urllib.request import Request, urlopen

NODES=7000
NT=0
WIN=10000
army={'b':(1,2),'w':(3,4)}
opp={'b':'w','w':'b'}
xy=[(2*(i%4)+i//4%2,i//4) for i in range(32)]
names=['abcdefgh'[x]+str(y+1) for x,y in xy]
def sq(x,y): return 4*y+x//2 if 0<=x<8 and 0<=y<8 else -1
ED=[tuple(tuple((m,sq(x+2*a,y+2*d)) for d in dirs for a in (-1,1) if (m:=sq(x+a,y+d))>=0) for x,y in xy) for dirs in ((),(1,),(1,-1),(-1,),(1,-1))]
mid=[{j:m for m,j in row if j>=0} for row in ED[2]]
def crown(p,i): return p==1 and i>=28 or p==3 and i<4
def parse(pos):
 t,s,n=pos.split(); return list(map('.bBwW'.index,t)),s,int(n)
def moves(b,s):
 steps=[]; caps=[]; enemy=army[opp[s]]
 def walk(i,p,path):
  end=True
  for m,j in ED[p][i]:
   c=b[m]
   if not c:
    if not path and not caps: steps.append((i,m))
   elif j>=0 and c in enemy and not b[j]:
    end=False; q=(path or (i,))+(j,)
    if crown(p,j): caps.append(q)
    else:
     b[i]=b[m]=0; b[j]=p; walk(j,p,q); b[i],b[m],b[j]=p,c,0
  if end and path: caps.append(path)
 for i,p in enumerate(b):
  if p in army[s]: walk(i,p,())
 return caps or steps
def do(b,m):
 i=m[0]; p=b[i]; b[i]=0; u=[(i,p)]
 if m[1] in mid[i]:
  for j in m[1:]:
   k=mid[i][j]; u.append((k,b[k])); b[k]=0; i=j
 b[m[-1]]=p+crown(p,m[-1]); return u
def undo(b,m,u):
 b[m[-1]]=0
 for i,p in u: b[i]=p
def evaluate(b,s):
 mat=pos=0; n=0
 for i,p in enumerate(b):
  if not p: continue
  n+=1; t=1 if p<3 else -1; x,y=xy[i]; a=y if t==1 else 7-y
  mat+=t*(100 if p%2 else 150)
  pos+=t*(2*a+6*(a==0) if p%2 else 2*(min(x,7-x)+min(y,7-y)))
  v=mat+pos+((mat>0)-(mat<0))*(24-n)*3
 return v if s=='b' else -v
class Limit(Exception): pass
def choose(position,legal):
 global NT
 rem=4500000-NT
 budget=NODES if rem>=NODES else rem if rem>2000 else 2000
 if len(legal)==1: return legal[0]
 b,s,_=parse(position)
 paths={''.join(map(names.__getitem__,m)):m for m in moves(b,s)}
 root=[m for m in legal if m in paths]
 if not root: return legal[0]
 hist={}; left=budget; tt={}
 def visit():
  nonlocal left
  if left<=0: raise Limit
  left-=1
 def child(m,side,d,a,z):
  u=do(b,m)
  try: return -search(side,d,a,z)
  finally: undo(b,m,u)
 def search(side,d,a,z):
  visit(); k=(bytes(b),side); e=tt.get(k)
  if e and e[0]>=d:
   _,f,v,_=e
   if not f or (v>=z if f==1 else v<=a): return v
  ms=moves(b,side)
  if not ms: return -WIN
  n=d-(ms[0][1] not in mid[ms[0][0]])
  if n<0: return evaluate(b,side)
  ms.sort(key=lambda m:(m==(e and e[3]),hist.get((side,m[0],m[-1]),0)),reverse=True)
  best=-WIN-1; lo=a; bm=ms[0]
  for m in ms:
   v=child(m,opp[side],n,-z,-a)
   if v>best: best,bm=v,m
   a=max(a,best)
   if a>=z:
    h=(side,m[0],m[-1]); hist[h]=hist.get(h,0)+d*d; break
  if not e or d>=e[0]: tt[k]=(d,1 if best>=z else 2 if best<=lo else 0,best,bm)
  return best
 first=paths[root[0]]; d=int(first[1] in mid[first[0]])
 try:
  while left:
   visit(); tt={}
   scores={m:child(paths[m],opp[s],d,-WIN,WIN) for m in root}
   root.sort(key=scores.get,reverse=True); d+=1
 except Limit: pass
 NT+=budget-left
 return root[0]
def post(path,body):
 req=Request(os.environ['MAKEFUN_ENV_URL']+path,json.dumps(body).encode(),{'Content-Type':'application/json'})
 with urlopen(req) as r: return json.load(r)
def main():
 while True:
  g=post('/game',{})
  if g['status']=='done': break
  while g['status']=='your_move':
   legal=g['legal_moves']
   try: m=choose(g['position'],legal)
   except Exception: m=legal[0]
   g=post('/move',{'game':g['game'],'move':m})
  print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
 print(f"done: {g['wins']} won, {g['draws']} drawn, {g['losses']} lost",file=sys.stderr)
if __name__=='__main__': main()
