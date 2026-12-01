import json,os,sys,urllib.request as u
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
def post(p,b):
 try:return json.load(u.urlopen(u.Request(U+p,json.dumps(b).encode())))
 except Exception as e:sys.exit(e)
DR=[1,1,-1,-1];DF=[-1,1,-1,1]
ST=[[-1]*4 for _ in range(32)];JU=[[-1]*4 for _ in range(32)];MI=[[-1]*32 for _ in range(32)]
for s in range(32):
 r=s//4;f=(s%4)*2+r%2
 for d in range(4):
  a=r+DR[d];c=f+DF[d]
  if 0<=a<8 and 0<=c<8:ST[s][d]=a*4+(c>>1)
  e=r+2*DR[d];h=f+2*DF[d]
  if 0<=e<8 and 0<=h<8:JU[s][d]=e*4+(h>>1);MI[s][e*4+(h>>1)]=a*4+(c>>1)
PM=[0]*32;PK=[0]*32;VT=[[0]*32 for _ in range(5)]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2
 PM[i]=[7,3,1,3,5,7,11,0][r]+(2 if f in(3,4) else 0)
 PK[i]=9-abs(r-3)-abs(f-3)
 VT[1][i]=100+PM[i];VT[2][i]=180+PK[i];VT[3][i]=-100-PM[28-i+2*(i%4)];VT[4][i]=-180-PK[28-i+2*(i%4)]
VA=[0,100,180,100,180]
N=[0];LIM=16000;TT={};KL=[[0]*2 for _ in range(64)]
class A(Exception):pass
def jdfs(b,s,q,pa,out):
 p=b[q];an=False
 for d in range(4) if p%2==0 else range(2*(s<0),2+2*(s<0)):
  m=ST[q][d];l=JU[q][d]
  if m>=0 and l>=0 and b[m] and(b[m]<3)!=(s==1) and b[l]==0:
   an=True;c=b[m];b[m]=0;b[q]=0;b[l]=p
   if p%2 and((s==1 and l>=28)or(s==-1 and l<4)):out.append(tuple(pa+[l]))
   else:jdfs(b,s,l,pa+[l],out)
   b[m]=c;b[q]=p;b[l]=0
 if not an and len(pa)>1:out.append(tuple(pa))
def gen(b,s):
 cp=[];mv=[]
 for i,p in enumerate(b):
  if p and(p<3)==(s==1):
   for d in range(4) if p%2==0 else range(2*(s<0),2+2*(s<0)):
    m=ST[i][d];l=JU[i][d]
    if l>=0 and b[m] and(b[m]<3)!=(s==1) and b[l]==0:jdfs(b,s,i,[i],cp);break
    if m>=0 and b[m]==0:mv.append((i,m))
 return cp or mv
def capv(b,m):
 v=0
 for a,c in zip(m,m[1:]):
  if abs(c-a)>5:v+=VA[b[MI[a][c]]]
 return v
def apply(b,m):
 p=b[m[0]];cp=[];b[m[0]]=0
 for a,c in zip(m,m[1:]):
  if abs(c-a)>5:q=MI[a][c];cp.append((q,b[q]));b[q]=0
 b[m[-1]]=p+(p==1 and m[-1]>=28 or p==3 and m[-1]<4)
 return p,cp
def undo(b,m,p,cp):
 b[m[-1]]=0
 for q,pc in cp:b[q]=pc
 b[m[0]]=p
def ev(b,s):
 t=0
 for i,p in enumerate(b):
  if p:t+=VT[p][i]
 return t*s
def qs(b,s,a,be,qd):
 N[0]+=1
 if N[0]>LIM:raise A
 ms=gen(b,s)
 if not ms:return-99990
 v=ev(b,s)
 if v>=be:return be
 if v>a:a=v
 if qd==0:return a
 cp=[m for m in ms if len(m)>2 or abs(m[1]-m[0])>5]
 if not cp:return a
 cp.sort(key=lambda m:-capv(b,m))
 for m in cp:
  p,c=apply(b,m);v=-qs(b,-s,-be,-a,qd-1);undo(b,m,p,c)
  if v>=be:return be
  if v>a:a=v
 return a
def sr(b,s,d,a,be,pl):
 N[0]+=1
 if N[0]>LIM:raise A
 k=(bytes(b),s);e=TT.get(k);bm=None
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1:a=max(a,e[1])
  else:be=min(be,e[1])
  if a>=be:return e[1]
  bm=e[3]
 ms=gen(b,s)
 if not ms:return-99990+pl
 if d<=0:return qs(b,s,a,be,10)
 ao=a;kl=KL[pl]
 ms.sort(key=lambda m:(m!=bm,m!=kl[0],m!=kl[1],-capv(b,m)))
 for j,m in enumerate(ms):
  p,c=apply(b,m)
  if j:v=-sr(b,-s,d-1,-a-1,-a,pl+1)
  else:v=-sr(b,-s,d-1,-be,-a,pl+1)
  if j and a<v<be:v=-sr(b,-s,d-1,-be,-a,pl+1)
  undo(b,m,p,c)
  if v>=be:
   if len(m)==2 and abs(m[1]-m[0])<=5:kl[1]=kl[0];kl[0]=m
   if abs(v)<90000:TT[k]=(d,v,1,m)
   return be
  if v>a:a=v;bm=m
 if abs(a)<90000:TT[k]=(d,a,0 if a>ao else 2,bm)
 return a
def choose(b,s):
 ms=gen(b,s)
 if len(ms)==1:return ms[0]
 if len(TT)>300000:TT.clear()
 N[0]=0;best=ms[0]
 for d in range(1,15):
  try:
   cur=None;cb=-10**9;a=-10**9
   for m in sorted(ms,key=lambda m:(m!=best,-capv(b,m))):
    p,c=apply(b,m);v=-sr(b,-s,d-1,-10**9,-a,1);undo(b,m,p,c)
    if v>cb:cb=v;cur=m
    if v>a:a=v
   best=cur
  except A:break
 return best
def sqn(q):return chr(97+(q%4)*2+(q//4)%2)+str(q//4+1)
def parse(p):
 f=p.split();return [".bBwW".index(c) for c in f[0]],1 if f[1]=="b" else-1
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b,s=parse(g["position"]);m=choose(b,s);mv="".join(sqn(q) for q in m)
  if mv not in g["legal_moves"]:mv=g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":mv})
