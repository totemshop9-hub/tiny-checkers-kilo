import json,os,sys,urllib.request
E=os.environ.get("MAKEFUN_ENV_URL")or sys.exit()
F="abcdefgh"
def P(p,b):
 r=urllib.request.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(r)as x:return json.load(x)
 except urllib.error.HTTPError as e:sys.exit(f"{p}:{e.code}")
def n(i,d,f):
 r=i//4;nr=r+d
 if nr<0 or nr>7:return None
 o=(i%4)*2+r%2+f
 if o<0 or o>7 or o%2!=nr%2:return None
 return nr*4+(o-nr%2)//2
def gc(b,s,path,cap,r):
 piece=b[path[-1]];k=piece.isupper();en="wW"if s=="b"else"bB"
 ds=[(1,-1),(1,1)]if s=="b"and not k else[(-1,-1),(-1,1)]if not k else[(-1,-1),(-1,1),(1,-1),(1,1)]
 fd=False
 for dr,df in ds:
  m=n(path[-1],dr,df);j=n(path[-1],2*dr,2*df)
  if m is not None and j is not None and j not in b and m in b and b[m] in en and m not in cap:
   fd=True;nb=dict(b);del nb[m];del nb[path[-1]];nb[j]=piece;gc(nb,s,path+[j],cap+[m],r)
 if not fd and len(path)>1:r.append((path,cap))
def gen(b,s):
 c=[];q=[];en="wW"if s=="b"else"bB";ow="bB"if s=="b"else"wB"
 for i,p in list(b.items()):
  if p not in ow:continue
  k=p.isupper();ds=[(1,-1),(1,1)]if s=="b"and not k else[(-1,-1),(-1,1)]if not k else[(-1,-1),(-1,1),(1,-1),(1,1)]
  for dr,df in ds:
   j=n(i,dr,df)
   if j is not None and j not in b:q.append(([i,j],[]))
   m=n(i,dr,df);j2=n(i,2*dr,2*df)
   if m is not None and j2 is not None and j2 not in b and m in b and b[m] in en:
    nb=dict(b);del nb[m];del nb[i];nb[j2]=p;gc(nb,s,[i,j2],[m],c)
 return c if c else q
def ap(b,path,cap):
 nb=dict(b)
 for c in cap:del nb[c]
 nb[path[-1]]=nb.pop(path[0])
 r=path[-1]//4;pc=nb[path[-1]]
 if pc=="b"and r==7:nb[path[-1]]="B"
 elif pc=="w"and r==0:nb[path[-1]]="W"
 return nb
def ev(b):
 s=0
 for i,p in b.items():
  r=i//4
  if p=="b":s+=100+r*3
  elif p=="B":s+=130+2
  elif p=="w":s-=100+(7-r)*3
  elif p=="W":s-=132
 return s
def ab(b,s,d,a,B):
 if d==0:return ev(b)
 mv=gen(b,s)
 if not mv:return -90000 if s=="b"else 90000
 ns="w"if s=="b"else"b"
 if s=="b":
  v=-90000
  for path,cap in mv:
   v=max(v,ab(ap(b,path,cap),ns,d-1,a,B));a=max(a,v)
   if a>=B:break
  return v
 v=90000
 for path,cap in mv:
  v=min(v,ab(ap(b,path,cap),ns,d-1,a,B));B=min(B,v)
  if a>=B:break
 return v
def ms(path):return "".join(F[(i%4)*2+i//4%2]+str(i//4+1)for i in path)
def pp(pos):
 p=pos.split();b={}
 for i,c in enumerate(p[0]):
  if c!=".":b[i]=c
 return b,p[1]
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b,s=pp(g["position"]);mv=gen(b,s)
  bv=-90000;bm=None
  for path,cap in mv:
   v=ab(ap(b,path,cap),"w"if s=="b"else"b",4,-90000,90000)
   if v>bv:bv=v;bm=path
  g=P("/move",{"game":g["game"],"move":ms(bm)})
 print(f"game {g['game']}: {g['outcome']}",file=sys.stderr)
