import json,os,sys
from urllib.request import Request,urlopen
from urllib.error import HTTPError
U=os.environ.get("MAKEFUN_ENV_URL")
F="abcdefgh"
NM=[F[(i%4)*2+(i//4&1)]+str(i//4+1) for i in range(32)]
def ix(g,h):
 return h*4+g//2 if 0<=g<8 and 0<=h<8 else -1
NB=[]
for s in range(32):
 r,f=s//4,(s%4)*2+(s//4&1)
 NB.append((ix(f-1,r+1),ix(f+1,r+1),ix(f-1,r-1),ix(f+1,r-1)))
MP={'.':0,'b':1,'B':2,'w':3,'W':4}
CF=[0,2,4,5,5,4,2,0]
AD=[0,4,8,13,19,26,34,45]
KC=[0,3,6,8,8,6,3,0]
KR=[0,2,5,7,7,5,2,0]
KV=225
def ev(b,_a=AD,_c=CF,_k=KC,_r=KR):
 s=0;m=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1;r=i//4;f=(i%4)*2+(r&1)
   if p==1:v=100+_a[r]+_c[f];w=100
   elif p==2:v=KV+_k[f]+_r[r];w=KV
   elif p==3:v=-100-_a[7-r]-_c[f];w=-100
   else:v=-KV-_k[f]-_r[r];w=-KV
   s+=v;m+=w
 return s+m*(24-n)//48
def caps(b,s,p,D,out,path,_n=NB):
 fd=0
 for d in D:
  m=_n[s][d]
  if m>=0:
   l=_n[m][d]
   if l>=0 and b[l]==0 and b[m] and (b[m]<3)!=(p<3):
    fd=1;v=b[m];b[m]=0;b[s]=0;b[l]=p
    if p==1 and l>27 or p==3 and l<4:out.append((path+[l],b.copy()))
    else:caps(b,l,p,D,out,path+[l])
    b[m]=v;b[s]=p;b[l]=0
 if not fd and len(path)>1:out.append((path,b.copy()))
def gen(b,sd,_c=caps,_n=NB):
 P=(1,2) if sd==0 else (3,4)
 out=[]
 for s in range(32):
  p=b[s]
  if p in P:_c(b,s,p,(0,1) if p==1 else (2,3) if p==3 else (0,1,2,3),out,[s])
 if out:return out,1
 for s in range(32):
  p=b[s]
  if p in P:
   for d in ((0,1) if p==1 else (2,3) if p==3 else (0,1,2,3)):
    t=_n[s][d]
    if t>=0 and b[t]==0:
     n2=b.copy();n2[t]=p;n2[s]=0
     if p==1 and t>27:n2[t]=2
     elif p==3 and t<4:n2[t]=4
     out.append(([s,t],n2))
 return out,0
class TO(Exception):pass
N=0;BUD=4000;TT={};KL={}
def S(b,sd,d,a,be,pl,nc,tp,_g=gen,_e=ev,_t=TT,_k=KL):
 global N
 N+=1
 if N>BUD:raise TO
 if nc>=40 or tp>=400:return 0
 ms,cap=_g(b,sd)
 if not ms:return -100000+pl
 if d<=0 and not cap:return _e(b) if sd==0 else -_e(b)
 k=(bytes(b),sd);e=_t.get(k);bm=None
 if e:
  if e[0]>=d:
   if e[2]==0 or e[2]==1 and e[1]<=a or e[2]==2 and e[1]>=be:return e[1]
  bm=e[3]
 if cap:ms.sort(key=lambda m:-len(m[0]))
 else:
  kk=_k.get(pl,())
  ms.sort(key=lambda m:0 if m[0] in kk else 1)
 if bm:
  for i in range(len(ms)):
   if ms[i][0]==bm:ms.insert(0,ms.pop(i));break
 a0=a;v=-999999;bp=None
 for i,(path,nb) in enumerate(ms):
  if i==0:x=-S(nb,1-sd,d-1,-be,-a,pl+1,0 if cap else nc+1,tp+1)
  else:
   x=-S(nb,1-sd,d-1,-a-1,-a,pl+1,0 if cap else nc+1,tp+1)
   if a<x<be:x=-S(nb,1-sd,d-1,-be,-a,pl+1,0 if cap else nc+1,tp+1)
  if x>v:v=x;bp=path
  if v>a:a=v
  if a>=be:
   if not cap:
    e=_k.setdefault(pl,[])
    if path in e:e.remove(path)
    e.insert(0,path);del e[2:]
   break
 _t[k]=(d,v,1 if v<=a0 else 2 if v>=be else 0,bp)
 return v
def choose(b,sd,nc,tp):
 global N,BUD,TT,KL
 ms,cap=gen(b,sd)
 if len(ms)==1:return ms[0][0]
 TT.clear();KL.clear();N=0
 BUD=22000 if tp<90 else 11000 if tp<150 else 6000 if tp<230 else 2400
 best=ms[0][0];d=1
 while d<=30:
  try:
   v=-999999;a=-999999
   for path,nb in ms:
    x=-S(nb,1-sd,d-1,-999999,-a,1,0 if cap else nc+1,tp+1)
    if x>v:v=x;best=path
    if v>a:a=v
  except TO:break
  for i in range(len(ms)):
   if ms[i][0]==best:ms.insert(0,ms.pop(i));break
  d+=1
 return best
def post(p,b):
 q=Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with urlopen(q) as r:return json.load(r)
 except HTTPError:sys.exit(1)
if U:
 while True:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   z=g["position"].split()
   mv=choose([MP[c] for c in z[0]],0 if z[1]=="b" else 1,int(z[2]),g["plies"])
   s="".join(NM[x] for x in mv)
   if s not in g["legal_moves"]:s=g["legal_moves"][0]
   g=post("/move",{"game":g["game"],"move":s})
