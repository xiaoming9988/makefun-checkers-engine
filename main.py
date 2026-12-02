import json,os,sys,urllib.request as q,urllib.error as E
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh"
S=[];J=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;s=[];j=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  a=r+dr;b=f+df;s.append(a*4+b//2 if 0<=a<8 and 0<=b<8 else -1)
  a=r+2*dr;b=f+2*df;j.append(a*4+b//2 if 0<=a<8 and 0<=b<8 else -1)
 S.append(s);J.append(j)
def nm(i):return F[(i%4)*2+(i//4)%2]+str(i//4+1)
D=((0,1,2,3),(2,3),(),(0,1),(0,1,2,3))
def jmps(b,i,p,pa):
 o=[]
 for d in D[p+2]:
  m=S[i][d];t=J[i][d]
  if m>=0 and t>=0 and b[m]*p<0 and b[t]==0:
   c=b[:];c[m]=0;c[i]=0;c[t]=p
   if p==1 and t>=28 or p==-1 and t<4:o.append(pa+(t,))
   else:
    r=jmps(c,t,p,pa+(t,));o+=r or [pa+(t,)]
 return o
def gen(b,sd):
 c=[];s=[]
 for i,p in enumerate(b):
  if p*sd<=0:continue
  c+=jmps(b,i,p,(i,))
  if not c:
   for d in D[p+2]:
    t=S[i][d]
    if t>=0 and b[t]==0:s.append((i,t))
 return c or s
def ap(b,pa):
 c=b[:];p=c[pa[0]];c[pa[0]]=0
 for a,z in zip(pa,pa[1:]):
  if abs(a//4-z//4)==2:
   r=(a//4+z//4)//2;f=((a%4)*2+(a//4)%2+(z%4)*2+(z//4)%2)//2;c[r*4+f//2]=0
 c[pa[-1]]=p*2 if abs(p)==1 and (p==1 and pa[-1]>=28 or p==-1 and pa[-1]<4) else p
 return c
def ev(b):
 s=0;t=0;k=0
 for i,p in enumerate(b):
  if not p:continue
  t+=1
  if abs(p)==2:k+=1 if p>0 else -1
  r=i//4;f=(i%4)*2+r%2
  if p==1:s+=100+6*r+(4 if r==0 else 0)+3-abs(f-3)
  elif p==-1:s-=100+6*(7-r)+(4 if r==7 else 0)+3-abs(f-3)
  elif p==2:s+=200+2*(3-abs(r-3))+2*(3-abs(f-3))
  else:s-=200+2*(3-abs(r-3))+2*(3-abs(f-3))
 if t<=8:s+=40*k
 return s
N=[0];L=[22000];T={};K={}
def sr(b,sd,d,a,be,pl,qd):
 N[0]+=1
 if N[0]>L[0]:raise StopIteration
 a0=a;be0=be;k=(tuple(b),sd,d);bm=None
 if k in T:
  v=T[k]
  if v[1]==0:return v[0]
  if v[1]==1 and v[0]>a:a=v[0]
  elif v[1]==2 and v[0]<be:be=v[0]
  if a>=be:return v[0]
  bm=v[2]
 ms=gen(b,sd)
 if not ms:return -9999+pl
 if d<=0:
  if abs(ms[0][0]//4-ms[0][1]//4)!=2:
   v=ev(b)*sd;T[k]=(v,0,None);return v
  if qd<=0:
   v=ev(b)*sd;T[k]=(v,0,None);return v
  d=0
 else:d-=1
 def key(m):
  return (0 if m==bm else 1,-len(m),0 if m in K.get(pl,()) else 1)
 ms.sort(key=key)
 best=-10**9;bb=None
 for j,m in enumerate(ms):
  if j==0:v=-sr(ap(b,m),-sd,d,-be,-a,pl+1,qd-1)
  elif j>=3 and d>=2 and abs(m[0]//4-m[1]//4)!=2:
   v=-sr(ap(b,m),-sd,d-2,-a-1,-a,pl+1,qd-1)
   if v>a:v=-sr(ap(b,m),-sd,d,-be,-a,pl+1,qd-1)
  else:
   v=-sr(ap(b,m),-sd,d,-a-1,-a,pl+1,qd-1)
   if a<v<be:v=-sr(ap(b,m),-sd,d,-be,-a,pl+1,qd-1)
  if v>best:best=v;bb=m
  if best>a:a=best
  if a>=be:
   K[pl]=(m,)+tuple(x for x in K.get(pl,()) if x!=m)[:1];break
 T[k]=(best,1 if best>=be0 else 2 if best<=a0 else 0,bb)
 return best
def best(b,sd,gn=1):
 ms=gen(b,sd)
 if len(ms)==1:return ms[0]
 L[0]=26000 if gn<9 else 20000 if gn<17 else 14000
 if len(T)>200000:T.clear()
 bm=ms[0];sc={}
 for d in(2,4,6,8,10,12):
  N[0]=0
  try:
   ms.sort(key=lambda m:-sc.get(m,0))
   bs=-10**9;s2={}
   for m in ms:
    v=-sr(ap(b,m),-sd,d-1,-10**9,10**9,1,10);s2[m]=v
    if v>bs:bs=v;bm=m
   sc=s2
  except StopIteration:break
 return bm
def post(p,body):
 r=q.Request(U+p,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
 try:
  with q.urlopen(r) as x:return json.load(x)
 except E.HTTPError as e:sys.exit(p+": HTTP "+str(e.code))
def parse(pos):
 t=pos.split()[0];b=[]
 for ch in t:b.append(0 if ch=='.' else 1 if ch=='b' else 2 if ch=='B' else -1 if ch=='w' else -2)
 return b,1 if pos.split()[1]=='b' else -1
if __name__=="__main__":
 while True:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   b,sd=parse(g["position"])
   m=best(b,sd,g["game"])
   g=post("/move",{"game":g["game"],"move":"".join(nm(i) for i in m)})
  print("game "+str(g["game"])+": "+str(g.get("outcome")),file=sys.stderr)
 print("done",file=sys.stderr)
