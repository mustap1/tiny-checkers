import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit(1)
F="abcdefgh";R=[i//4 for i in range(32)];C=[(i%4)*2+i//4%2 for i in range(32)]
SN=[F[C[i]]+str(R[i]+1) for i in range(32)]
DR=[1,1,-1,-1];DF=[-1,1,-1,1];ST=[[-1]*4 for _ in range(32)];JP=[[-1]*4 for _ in range(32)]
for s in range(32):
 for d in range(4):
  r=R[s]+DR[d];f=C[s]+DF[d]
  if 0<=r<8 and 0<=f<8:ST[s][d]=r*4+f//2
  r+=DR[d];f+=DF[d]
  if 0<=r<8 and 0<=f<8:JP[s][d]=r*4+f//2
AV=[0,0,2,4,7,11,16,0];PM=[0]*32;PK=[0]*32
for s in range(32):
 r=R[s];f=C[s];m=AV[r]
 if 2<=r<=5 and 2<=f<=5:m+=3
 if f in(0,7):m-=1
 if r==0:m+=8 if f in(2,6) else 4 if f==4 else 0
 PM[s]=m;PK[s]=3*(min(f,7-f)+min(r,7-r))-6
KV=200;BUD=30000;N=[0];TT={};X=Exception
def ds(p,s):
 return range(4) if p in(2,4) else(0,1) if s==0 else(2,3)
def cr(p,s,t):
 return p in(1,3) and(t>=28 if s==0 else t<4)
def jm(b,q,p,pa,ca,ou,s):
 a=0
 for d in ds(p,s):
  m=ST[q][d];l=JP[q][d]
  if m>=0 and l>=0 and b[l]==0 and b[m] and(b[m]<3)!=(s==0):
   a=1;t=b[m];b[q]=0;b[l]=p;b[m]=0
   if cr(p,s,l):ou.append((tuple(pa+[l]),tuple(ca+[m]),1))
   else:jm(b,l,p,pa+[l],ca+[m],ou,s)
   b[q]=p;b[l]=0;b[m]=t
 if not a and ca:ou.append((tuple(pa),tuple(ca),0))
def gn(b,s):
 us=(1,2) if s==0 else(3,4);ou=[]
 for i,p in enumerate(b):
  if p in us:jm(b,i,p,[i],[],ou,s)
 if ou:return ou
 for i,p in enumerate(b):
  if p in us:
   for d in ds(p,s):
    t=ST[i][d]
    if t>=0 and b[t]==0:ou.append(((i,t),(),1 if cr(p,s,t) else 0))
 return ou
def ev(b,s):
 t=0;a=0
 for i,p in enumerate(b):
  if p==1:t+=100+PM[i];a+=100
  elif p==2:t+=KV+PK[i];a+=KV
  elif p==3:t-=100+PM[31-i];a-=100
  elif p==4:t-=KV+PK[i];a-=KV
 t+=a*abs(a)//400
 return t if s==0 else-t
def ap(b,m):
 p=b[m[0][0]];b[m[0][0]]=0;tk=[]
 for c in m[1]:tk.append(b[c]);b[c]=0
 b[m[0][-1]]=p+1 if m[2] and p in(1,3) else p
 return(p,tk)
def un(b,m,z):
 p,tk=z;b[m[0][-1]]=0;b[m[0][0]]=p
 for c,v in zip(m[1],tk):b[c]=v
def key(m,b):
 return sum(200 if b[c] in(2,4) else 100 for c in m[1])+(150 if m[2] else 0)
def qs(b,s,a,be,pl,q):
 N[0]+=1
 if N[0]>BUD:raise X
 v=ev(b,s)
 if v>=be:return be
 if v>a:a=v
 ms=gn(b,s)
 if not ms:return-99999+pl
 cp=[m for m in ms if m[1]]
 if not cp:return a
 cp.sort(key=lambda m:-key(m,b))
 for m in cp:
  z=ap(b,m);v=-qs(b,1-s,-be,-a,pl+1,0);un(b,m,z)
  if v>=be:return be
  if v>a:a=v
 return a
def sr(b,s,d,a,be,pl,q):
 N[0]+=1
 if N[0]>BUD:raise X
 if d<=0:return qs(b,s,a,be,pl,q)
 ms=gn(b,s)
 if not ms:return-99999+pl
 k=(bytes(b),s);tm=TT.get(k)
 ms.sort(key=lambda m:-key(m,b))
 if tm in ms:ms.remove(tm);ms.insert(0,tm)
 bst=None
 for m in ms:
  z=ap(b,m);v=0 if q>=39 and not m[1] else-sr(b,1-s,d-1,-be,-a,pl+1,0 if m[1] else q+1);un(b,m,z)
  if v>=be:return be
  if v>a:a=v;bst=m
 if bst:TT[k]=bst
 return a
def root(b,s,ms,q):
 if len(ms)==1:return ms[0]
 N[0]=0;TT.clear();bm=ms[0];sc={m:0 for m in ms}
 for d in range(1,13):
  try:
   a=-10**9;cur=bm;ns={}
   for m in ms:
    z=ap(b,m);v=0 if q>=39 and not m[1] else-sr(b,1-s,d-1,-10**9,-a,1,0 if m[1] else q+1);un(b,m,z);ns[m]=v
    if v>a:a=v;cur=m
   bm=cur;sc=ns;ms.sort(key=lambda m:-sc[m])
  except X:break
 return bm
def post(p,bo):
 r=u.Request(E+p,data=json.dumps(bo).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r) as x:return json.load(x)
 except Exception as e:return{"status":"err","error":str(e)}
MP={"b":1,"B":2,"w":3,"W":4}
while 1:
 g=post("/game",{})
 if g.get("status")=="done":break
 if g.get("status")!="your_move":sys.exit(1)
 t=g["position"].split();b=[MP.get(ch,0) for ch in t[0]];s=0 if t[1]=="b" else 1
 legal=g["legal_moves"];ms=gn(b,s)
 if int(t[2])>=38:
  cp=[m for m in ms if m[1]]
  if cp:ms=cp
 q=int(t[2])
 try:m=root(b,s,ms,q)
 except X:m=ms[0]
 txt="".join(SN[x] for x in m[0])
 if txt not in legal:txt=legal[0]
 g=post("/move",{"game":g["game"],"move":txt})
 if g.get("status")=="err":
  g=post("/move",{"game":g["game"],"move":legal[0]})
