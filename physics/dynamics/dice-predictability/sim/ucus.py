import math, os, subprocess, sys, numpy as np, model, ortak as p
D0=[1e-2,1e-3,1e-4,1e-5,1e-6,1e-7,1e-9]; B=float(sys.argv[1]); n=int(sys.argv[2]); XML=sys.argv[4]; dt=float(sys.argv[5])
rng=np.random.default_rng(31); bks=p.bk_uret(rng,n)
satir=[]; no=0
for y,yw,x,yy in bks:
    satir.append("%d %g 2.5 %g %d %.15f %.15f %.15f 0 0 0 1"%(no,dt,B,y,yw,x,yy)); no+=1
    f=rng.uniform(0,2*math.pi)
    for d0 in D0:
        s=d0/math.sqrt(2); satir.append("%d %g 2.5 %g %d %.15f %.15f %.15f %.6e %.6e %.6e 1"%(no,dt,B,y,yw,x,yy,s*0.008*math.cos(f),s*0.008*math.sin(f),s)); no+=1
os.makedirs("iz_ucus",exist_ok=True)
env=dict(os.environ,T_KES="1.3",P_ANI=sys.argv[3])
parca=[satir[k::2] for k in range(2)]
ps=[subprocess.Popen(["./kosucu2",XML,"iz_ucus"],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,env=env) for _ in parca]

tb={}
for pr,pc in zip(ps,parca): pr.stdin.write("\n".join(pc)+"\n"); pr.stdin.close()  # iki süreç paralel başlar
kacan=0; kacan_no=set()
for pr in ps:
    o,e=pr.communicate()  # stdout ve stderr birlikte boşaltılır
    for l in e.splitlines():
        a=l.split(); tb[int(a[1])]=float(a[2][2:])
    for l in o.splitlines():
        if int(l.split()[7]): kacan+=1; kacan_no.add(int(l.split()[0]))
    if pr.returncode!=0: raise SystemExit("kosucu2 hata kodu %d"%pr.returncode)
m=len(D0)+1; T=np.full((n,len(D0)),np.nan)
for i in range(n):
    ref=np.loadtxt("iz_ucus/iz_%d.txt"%(m*i))
    for j in range(len(D0)):
        k_=m*i+1+j
        a=np.loadtxt("iz_ucus/iz_%d.txt"%k_); k=min(len(a),len(ref)); d=p.durum_farki(a[:k],ref[:k])
        if m*i in kacan_no or k_ in kacan_no: continue
        if k_ in tb and (d>0.1).any(): T[i,j]=ref[np.argmax(d>0.1),0]-tb[k_]
print("B %g mm, bozma P_ANI=%s sonrasi ilk havada an; d>0.1 suresi (bozmadan itibaren) medyan: %s; ceyrekler alt: %s"%(B*1e3,sys.argv[3]," ".join("%.0e:%.3f"%(d,t) for d,t in zip(D0,np.nanmedian(T,0)))," ".join("%.3f"%t for t in np.nanpercentile(T,25,axis=0))))
tetik=sum(1 for i in range(n) for j in range(len(D0)) if m*i+1+j in tb)
print("%s: bozma tetiklenen %d / %d, esik asmayan %d, kacan %d"%(XML,tetik,n*len(D0),int(np.isnan(T).sum()),kacan))
np.savetxt("sonuc/ayrisma_%s_B%g.txt"%(XML.replace("art_","").replace(".xml",""),B*1e3),T,fmt="%.4f")
