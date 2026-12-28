import json,math,sys
t=json.load(open(sys.argv[1]));s=t["transform"];sx,sy=s["scale"];tx,ty=s["translate"]
A=[]
for a in t["arcs"]:
    x=y=0;o=[]
    for d in a:
        x+=d[0];y+=d[1];o.append((x*sx+tx,y*sy+ty))
    A.append(o)
def pr(lo,la):
    l,p=math.radians(lo),math.radians(la);p2=p*p;p4=p2*p2
    x=l*(0.8707-0.131979*p2+p4*(-0.013791+p4*(0.003971*p2-0.001529*p4)))
    y=p*(1.007226+p2*(0.015085+p4*(-0.044475+0.028874*p2-0.005916*p4)))
    return 500+x*182.8,250-y*182.8
def simp(p,e):
    if len(p)<3:return p
    a,b=p[0],p[-1];dx,dy=b[0]-a[0],b[1]-a[1];n=math.hypot(dx,dy);m=0;k=0
    for i in range(1,len(p)-1):
        q=p[i];d=abs(dy*(q[0]-a[0])-dx*(q[1]-a[1]))/n if n else math.hypot(q[0]-a[0],q[1]-a[1])
        if d>m:m,k=d,i
    return simp(p[:k+1],e)[:-1]+simp(p[k:],e) if m>e else [a,b]
def keep(a):
    P=[pr(*q)+(i,) for i,q in enumerate(a)]
    return [a[p[2]] for p in simp(P,.12)]
S=[keep(a) for a in A]
def unwrap(r):
    o=[r[0]];k=0
    for a,b in zip(r,r[1:]):
        if b[0]-a[0]>180:k-=360
        elif b[0]-a[0]<-180:k+=360
        o.append((b[0]+k,b[1]))
    if min(p[0] for p in o)<-181:o=[(x+360,y) for x,y in o]
    return o
out=[]
for g in t["objects"]["countries"]["geometries"]:
    if g.get("id")=="010" or not g.get("arcs"):continue
    polys=[g["arcs"]] if g["type"]=="Polygon" else g["arcs"];d=""
    for poly in polys:
        for ring in poly:
            pts=[]
            for i in ring:
                a=S[i] if i>=0 else S[~i][::-1];pts+=a[1:] if pts else a
            pts=[pr(*q) for q in unwrap(pts)]
            xs=[p[0] for p in pts];ys=[p[1] for p in pts]
            if (max(xs)-min(xs))*(max(ys)-min(ys))<.12:continue
            d+="M"+"L".join(f"{x:.1f} {y:.1f}" for x,y in pts)+"Z"
    if d:out.append(json.dumps({"id":g.get("id",""),"n":g["properties"]["name"],"d":d},ensure_ascii=False))
open(sys.argv[2],"w").write("[\n"+",\n".join(out)+"\n]\n");print(len(out))
