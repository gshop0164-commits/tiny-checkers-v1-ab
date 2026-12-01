import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL is not set")
F="abcdefgh"
R=[i//4 for i in range(32)]
C=[(i%4)*2+i//4%2 for i in range(32)]
N=[F[C[i]]+str(R[i]+1) for i in range(32)]
J=[[]for _ in range(32)]
T=[[]for _ in range(32)]
M=[]
for i in range(32):
 r,f=R[i],C[i];M.append((7-r)*4+(7-f)//2)
 for a,b in((1,1),(1,-1),(-1,1),(-1,-1)):
  if 0<=r+a<8 and 0<=f+b<8:T[i].append((r+a)*4+(f+b)//2)
  if 0<=r+2*a<8 and 0<=f+2*b<8:J[i].append(((r+a)*4+(f+b)//2,(r+2*a)*4+(f+2*b)//2))
V=[R[i]*7+max(0,3-abs(C[i]-3))for i in range(32)]
W=[V[M[i]]for i in range(32)]
Y=[6-abs(C[i]-3)-abs(R[i]-3)for i in range(32)]
D={}
def cp(b,s,p,q,c,o):
 w=b[p];k=w in(2,4);d=1 if s==0 else-1;f=0
 for m,l in J[p]:
  if b[m]and(b[m]>2)==(s==0)and not b[l]and(k or R[l]-R[p]==2*d):
   f=1;v=b[m];b[m]=0;b[p]=0;b[l]=w
   if(w==1 and R[l]==7)or(w==3 and R[l]==0):o.append((q+[l],c+[m]));b[l]=0;b[m]=v;b[p]=w
   else:
    cp(b,s,l,q+[l],c+[m],o);b[l]=0;b[m]=v;b[p]=w
 if not f and c:o.append((q,c))
def gn(b,s):
 c=[]
 for i in range(32):
  p=b[i]
  if p and(p<3)==(s==0):cp(b,s,i,[i],[],c)
 if c:return c
 m=[]
 for i in range(32):
  p=b[i]
  if p and(p<3)==(s==0):
   for j in T[i]:
    if not b[j]and(p in(2,4)or R[j]-R[i]==(1 if s==0 else-1)):m.append(([i,j],[]))
 return m
def ev(b,s):
 t=0
 for i in range(32):
  p=b[i]
  if p==1:t+=100+V[i]
  elif p==2:t+=175+Y[i]
  elif p==3:t-=100+W[i]
  elif p==4:t-=175+Y[i]
 return t if s==0 else-t
def ap(b,m):
 q,c=m;p=b[q[0]];v=[b[x]for x in c];b[q[0]]=0
 for x in c:b[x]=0
 b[q[-1]]=p+(p==1 and R[q[-1]]==7)+(p==3 and R[q[-1]]==0)
 return p,v
def un(b,m,z):
 q,c=m;p,v=z;b[q[-1]]=0
 for x,y in zip(c,v):b[x]=y
 b[q[0]]=p
def qs(b,s,a,be,q):
 c=[]
 for i in range(32):
  p=b[i]
  if p and(p<3)==(s==0):cp(b,s,i,[i],[],c)
 if not c or q<=0:return ev(b,s)
 r=-99999
 for m in c:
  z=ap(b,m);v=-qs(b,1-s,-be,-a,q-1);un(b,m,z)
  if v>r:r=v
  if v>a:a=v
  if a>=be:break
 return r
def ab(b,s,d,a,be,y):
 if d<=0:return qs(b,s,a,be,10)
 k=(bytes(b),s);e=D.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>a:a=e[1]
  elif e[2]==2 and e[1]<be:be=e[1]
  if a>=be:return e[1]
 m=gn(b,s)
 if not m:return-10000+y
 m.sort(key=lambda z:-(sum(175 if b[x]in(2,4)else 100 for x in z[1])+60*((b[z[0][0]]==1 and R[z[0][-1]]==7)or(b[z[0][0]]==3 and R[z[0][-1]]==0))))
 if e and e[3]in m:m.remove(e[3]);m.insert(0,e[3])
 r=-99999;f=2;h=m[0]
 for z in m:
  w=ap(b,z);v=-ab(b,1-s,d-1,-be,-a,y+1);un(b,z,w)
  if v>r:r=v;h=z
  if v>a:a=v;f=0
  if a>=be:f=1;break
 D[k]=(d,r,f,h);return r
def rt(b,s):
 m=gn(b,s)
 if len(m)<2:return m[0]
 g=m[0]
 for d in(2,4,6,8):
  a=-99999;h=m[0]
  m.sort(key=lambda z:-(sum(175 if b[x]in(2,4)else 100 for x in z[1])))
  m.remove(g);m.insert(0,g)
  for z in m:
   w=ap(b,z);v=-ab(b,1-s,d-1,-99999,-a,1);un(b,z,w)
   if v>a:a=v;h=z
  g=h
 return g
def ps(p,y):
 q=u.Request(E+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(q)as r:return json.load(r)
 except Exception as e:sys.exit(f"{p}: {e}")
def ch(t,l):
 p=t.split();b=[0]*32
 for i,x in enumerate(p[0]):b[i]=".bBwW".index(x)
 s=0 if p[1]=="b"else 1
 z=rt(b,s);v="".join(N[i]for i in z[0])
 return v if v in l else l[0]
while 1:
 g=ps("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=ps("/move",{"game":g["game"],"move":ch(g["position"],g["legal_moves"])})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
