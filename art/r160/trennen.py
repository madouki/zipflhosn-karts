"""R160: deckungsgleiche Flaechen in einzelnen Modellen trennen (Flimmern). Doppelte Dreiecke werden zu Nullflaechen, buendig
ueberlappende Bauteile mit gleicher Blickrichtung ruecken um `ab` Meter auseinander. Aufruf: trennen.py datei.glb netz[,netz] [ab]"""
import json,struct,numpy as np,sys,collections
f=sys.argv[1];NZ=sys.argv[2].split(',') if len(sys.argv)>2 else [''];ab=float(sys.argv[3]) if len(sys.argv)>3 else .02
b=open(f,'rb').read();n=struct.unpack('<I',b[12:16])[0];j=json.loads(b[20:20+n]);bn=bytearray(b[28+n:]);W={5126:'<f4',5123:'<u2',5125:'<u4',5121:'u1'}
def sicht(i):
    a=j['accessors'][i];v=j['bufferViews'][a['bufferView']];c={'SCALAR':1,'VEC2':2,'VEC3':3}[a['type']];t=np.dtype(W[a['componentType']]);o=v.get('byteOffset',0)+a.get('byteOffset',0);st=v.get('byteStride',0) or t.itemsize*c
    return np.ndarray((a['count'],c),t,bn,o,(st,t.itemsize))
nm={}
for x in j['nodes']:
    if 'mesh' in x:nm.setdefault(x['mesh'],x.get('name',''))
for mi,m in enumerate(j['meshes']):
    if NZ!=[''] and not any(k in nm.get(mi,'')+'|'+m.get('name','') for k in NZ):continue
    for p in m['primitives']:
        P=sicht(p['attributes']['POSITION']);I=sicht(p['indices'])
        if P.dtype!=np.float32:print('gepackt');continue
        X=I.reshape(-1,3).astype(np.int64);T=P[X].astype(float);_,w=np.unique(np.round(P*2000).astype(np.int64),axis=0,return_inverse=True);w=w.reshape(-1);ix=w[X]
        # 1) doppelte Dreiecke
        seh={};dop=0
        for k,t in enumerate(map(tuple,np.sort(ix,1).tolist())):
            if len(set(t))<3:continue
            if t in seh:I[k*3+1]=I[k*3];I[k*3+2]=I[k*3];dop+=1
            else:seh[t]=k
        # 2) Bauteile
        par=np.arange(len(P))
        fd=lambda a:a if par[a]==a else fd2(a)
        def fd2(a):
            while par[a]!=a:par[a]=par[par[a]];a=par[a]
            return a
        erst={}
        for i,k in enumerate(w):
            if k in erst:par[fd2(i)]=fd2(erst[k])
            else:erst[k]=i
        for t in X:par[fd2(t[0])]=fd2(t[1]);par[fd2(t[1])]=fd2(t[2])
        co=np.array([fd2(i) for i in range(len(P))]);tc=co[X[:,0]];N=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);A=np.linalg.norm(N,axis=1)/2;N/=2*A[:,None]+1e-12;D=(N*T[:,0]).sum(1);G=collections.defaultdict(list)
        gr=collections.Counter()
        for c,a in zip(tc,A):gr[c]+=a
        for k in np.nonzero(A>1e-4)[0]:G[tuple(np.round(N[k]*60).astype(int))+(int(round(D[k]*60)),)].append(k)
        sch={}
        for g in G.values():
            if len({tc[k] for k in g})<2 or len(g)>1500:continue
            nn=N[g[0]];u=np.cross(nn,[1,0,0] if abs(nn[0])<.8 else [0,1,0]);u/=np.linalg.norm(u);v=np.cross(nn,u);Q=np.stack([T[g]@u,T[g]@v],2);lo=Q.min(1);hi=Q.max(1)
            for a in range(len(g)):
                for c in range(a+1,len(g)):
                    x,y=g[a],g[c]
                    if tc[x]==tc[y] or (np.minimum(hi[a],hi[c])-np.maximum(lo[a],lo[c])<.02).any():continue
                    kl=x if (gr[tc[x]],tc[x])<(gr[tc[y]],tc[y]) else y;sch.setdefault((tc[kl],tuple(np.round(N[kl],1))),(kl,N[kl]))
        # 3) Deckel in derselben Ebene wie die Flaeche darunter (gleiches Bauteil, Gegenrichtung): hintere Lage entfaellt
        H=collections.defaultdict(lambda:([],[]));dk=0
        for k in np.nonzero(A>1e-5)[0]:
            v=1 if N[k][np.abs(N[k]).argmax()]>0 else -1;H[(tc[k],)+tuple(np.round(N[k]*v*40).astype(int))+(int(round(D[k]*v*400)),)][v<0].append(k)
        for (c,*_),(g,h) in H.items():
            if not g or not h:continue
            if len(g)>len(h):g,h=h,g
            nn=N[g[0]];u=np.cross(nn,[1,0,0] if abs(nn[0])<.8 else [0,1,0]);u/=np.linalg.norm(u);v=np.cross(nn,u);fl=lambda q:A[q].sum()
            def drin(pt,q):
                z=[(q[(i+1)%3][0]-q[i][0])*(pt[1]-q[i][1])-(q[(i+1)%3][1]-q[i][1])*(pt[0]-q[i][0]) for i in range(3)];return min(z)>-1e-6 or max(z)<1e-6
            QH=np.stack([T[h]@u,T[h]@v],2);t=sum(any(drin(np.array([T[k].mean(0)@u,T[k].mean(0)@v]),q) for q in QH) for k in g)
            if t==len(g) and fl(g)<=fl(h)*1.05:
                for k in g:I[k*3+1]=I[k*3];I[k*3+2]=I[k*3];dk+=1
        # verschiebt je kleinerem Bauteil die Ecken, die auf der strittigen Ebene liegen
        n2=0;st=collections.Counter()
        for (c,_),(k,nn) in sch.items():
            e=np.nonzero((co==c)&(np.abs(P@nn-T[k][0]@nn)<.004))[0];stufe=1+st[c]%1;P[e]+=(nn*ab*(1+(int(c)%3)*.6)).astype(np.float32);n2+=1
        # 4) Leuchtscheiben unter Pilzhueten: der Hut schliesst in derselben Ebene ab, die Scheibe rueckt etwas darunter
        mn=j['materials'][p['material']]['name'];gl=0
        if 'glut' in sys.argv[4:] and mn.startswith('Glut'):
            for c in np.unique(co):
                e=np.nonzero(co==c)[0];sp=np.ptp(P[e],0)
                if max(sp[0],sp[2])>1.1 and sp[1]<.75*max(sp[0],sp[2]):P[e,1]-=np.float32(ab);gl+=1
        if gl:print(nm.get(mi),mn,'Scheiben',gl)
        a=j['accessors'][p['attributes']['POSITION']]
        if 'min' in a:a['min']=[float(x) for x in P.min(0)];a['max']=[float(x) for x in P.max(0)]
        if dop or n2 or dk:print(f.split('/')[-1],nm.get(mi),j['materials'][p['material']]['name'],'doppelt',dop,'getrennt',n2,'Deckel',dk)
t=json.dumps(j,separators=(',',':'),ensure_ascii=False).encode();t+=b' '*(-len(t)%4);r=b[20+n:28+n]+bytes(bn);open(f,'wb').write(b[:8]+struct.pack('<I',20+len(t)+len(r))+struct.pack('<I',len(t))+b[16:20]+t+r)
