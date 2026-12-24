// R132 Leben in der freien Welt: Ausfluegler im Kart auf den Wegen und Bewohner in den Vierteln. Reine Rechnung (leute.test.mjs).
const TAU=Math.PI*2,hyp=Math.hypot,dreh=(a,b)=>Math.atan2(Math.sin(a-b),Math.cos(a-b));
const nah=(P,x,z)=>{let b=0,bd=1e18;P.forEach((p,i)=>{const d=(p.x-x)**2+(p.z-z)**2;if(d<bd){bd=d;b=i;}});return b;};
/** Wegenetz: zwei Rundwege, dazwischen Verbindungen [innen, aussen], die sich am Ring treffen. innen[0]/aussen[0] liegen am Ring. */
export function wegenetz(W,K,paare){const v=paare.map(([a,b])=>({a,b,wi:nah(W,a.at(-1).x,a.at(-1).z),ki:nah(K,b.at(-1).x,b.at(-1).z),q:[{...a[0]},{x:a[0].x*.66+b[0].x*.34,z:a[0].z*.66+b[0].z*.34},{x:a[0].x*.34+b[0].x*.66,z:a[0].z*.34+b[0].z*.66},{...b[0]}]}));return {W,K,v};}
const schritt=P=>{let l=0;const n=Math.min(12,P.length-1);for(let i=0;i<n;i++)l+=hyp(P[i+1].x-P[i].x,P[i+1].z-P[i].z);return l/n;};
const bahn=(P,rund,i,r,art,v=-1)=>({P,rund,i,r,art,v,st:schritt(P)});
export function neuerFahrer(N,rnd,p,von=90,bis=240){for(let k=0;k<60;k++){const z=rnd(),B=z<.36?bahn(N.W,true,0,1,'W'):z<.72?bahn(N.K,true,0,1,'K'):(()=>{const v=Math.floor(rnd()*N.v.length);return rnd()<.5?bahn(N.v[v].a,false,0,1,'a',v):bahn(N.v[v].b,false,0,1,'b',v);})();B.r=rnd()<.5?1:-1;B.i=rnd()*(B.P.length-1);
  const q=B.P[Math.floor(B.i)],d=hyp(q.x-p.x,q.z-p.z);if(d<von||d>bis)continue;const f={B,x:q.x,z:q.z,h:(q.a||0)+(B.r<0?Math.PI:0),v:0,soll:13+rnd()*6,lat:2.3,sx:0,sz:0,wart:0,aus:0,huCd:0,letzt:-1};return f;}return null;}
function weiter(N,f,rnd){const {art,v,r}=f.B,q=N.v[v];
 if(art==='a')f.B=r>0?bahn(N.W,true,q.wi,rnd()<.5?1:-1,'W'):bahn(q.q,false,0,1,'q',v);
 else if(art==='b')f.B=r>0?bahn(N.K,true,q.ki,rnd()<.5?1:-1,'K'):bahn(q.q,false,q.q.length-1,-1,'q',v);
 else f.B=r>0?bahn(q.b,false,0,1,'b',v):bahn(q.a,false,0,1,'a',v);f.letzt=v;}
/** k: Spieler {x,z,speed}, hind: andere [{x,z}] auf dem Weg. Ereignisse: 'rempel', 'hupe', 'gruss'. */
export function fahrerStep(N,f,k,hind,rnd,dt){const E=[],B=f.B,ux=Math.sin(f.h),uz=Math.cos(f.h),vorn=(q,l,b)=>{const dx=q.x-f.x,dz=q.z-f.z,a=dx*ux+dz*uz,s=dx*uz-dz*ux;return a>0&&a<l&&Math.abs(s)<b;};
 f.huCd=Math.max(0,f.huCd-dt);f.grCd=Math.max(0,(f.grCd||0)-dt);const zu=vorn(k,12,2.6),stau=hind.some(q=>q!==f&&vorn(q,11,2.2));let soll=f.soll;if(zu||stau)soll=zu?Math.min(soll,Math.max(0,Math.abs(k.speed)-1)):4;
 if(zu&&f.v<3){f.wart+=dt;if(f.wart>1.1&&f.huCd<=0){E.push('hupe');f.huCd=4;}if(f.wart>1.8){f.aus=2.6;f.wart=0;}}else f.wart=Math.max(0,f.wart-dt);
 f.aus=Math.max(0,f.aus-dt);if(f.aus>0)soll=8;f.v+=(soll-f.v)*Math.min(1,dt*(soll<f.v?3.2:1.1));
 const lat=f.aus>0?-4.2:2.3;f.lat+=(lat-f.lat)*Math.min(1,dt*2.2);
 const alt=B.i;B.i+=B.r*f.v*dt/B.st;const n=B.P.length;
 if(B.rund){for(let j=0;j<N.v.length;j++){const g=B.art==='W'?N.v[j].wi:N.v[j].ki;if(j!==f.letzt&&(alt-g)*(B.i-g)<0&&Math.abs(alt-g)<2&&rnd()<.4){f.B=bahn(B.art==='W'?N.v[j].a:N.v[j].b,false,(B.art==='W'?N.v[j].a:N.v[j].b).length-1,-1,B.art==='W'?'a':'b',j);f.letzt=j;break;}if(j===f.letzt&&Math.abs(B.i-g)>14)f.letzt=-1;}
  if(f.B===B)B.i=((B.i%n)+n)%n;}
 else if(B.i<=0||B.i>=n-1)weiter(N,f,rnd);
 const C=f.B,m=C.P.length,i0=Math.floor(C.i),i1=C.rund?(i0+1)%m:Math.min(m-1,i0+1),a=C.P[C.rund?i0%m:Math.max(0,Math.min(m-1,i0))],b=C.P[i1],t=C.i-i0,dx=b.x-a.x,dz=b.z-a.z,l=hyp(dx,dz)||1,wx=dx/l*C.r,wz=dz/l*C.r;
 const tx=a.x+dx*t-wz*f.lat,tz=a.z+dz*t+wx*f.lat,ox=f.x,oz=f.z,g=Math.min(1,dt*5);
 f.sx*=Math.exp(-dt*3);f.sz*=Math.exp(-dt*3);f.x+=(tx+wx*f.v/5-f.x)*g+f.sx*dt;f.z+=(tz+wz*f.v/5-f.z)*g+f.sz*dt;const mv=hyp(f.x-ox,f.z-oz);if(mv>.01*1&&f.v>.6){const w=dreh(Math.atan2(f.x-ox,f.z-oz),f.h);f.st=Math.max(-1,Math.min(1,w*3));f.h+=w*Math.min(1,dt*6);}else f.st=0;
 const kx=k.x-f.x,kz=k.z-f.z,d=hyp(kx,kz)||.01;if(d<2.7&&Math.abs((k.y||0)-(f.y||0))<2){const w=Math.max(4,Math.abs(k.speed)*.75);f.sx-=kx/d*w;f.sz-=kz/d*w;f.x=k.x-kx/d*2.7;f.z=k.z-kz/d*2.7;E.push('rempel');}
 else if(d<17&&!(f.grCd>0)&&!zu){f.grCd=12;E.push('gruss');}
 return E;}
/** Bewohner eines Platzes. frei(x,z,r) sagt, ob dort jemand stehen kann. */
export function neueLeute(o,n,rnd,frei){const L=[];for(let i=0;i<n;i++){let q=null;for(let v=0;v<40&&!q;v++){const a=rnd()*TAU,r=o.r0+rnd()*(o.r1-o.r0),x=o.x+Math.sin(a)*r,z=o.z+Math.cos(a)*r;if(frei(x,z,1.4))q={x,z};}if(!q)continue;L.push({...q,hx:q.x,hz:q.z,zx:q.x,zz:q.z,h:rnd()*TAU,warte:rnd()*5,geh:0,hop:0,vx:0,vz:0,ph:rnd()*9,froh:0,typ:Math.floor(rnd()*3)});}return L;}
/** Rechnet einen Platz weiter. Ereignisse: ['huch',person]. */
export function leuteStep(L,k,rnd,frei,dt){const E=[],kv=Math.abs(k.speed);for(const p of L){const dx=p.x-k.x,dz=p.z-k.z,d=hyp(dx,dz)||.01;p.froh=Math.max(0,p.froh-dt);
  if(p.hop>0){p.hop=Math.max(0,p.hop-dt);const x=p.x+p.vx*dt,z=p.z+p.vz*dt;if(frei(x,z,.7)){p.x=x;p.z=z;}if(p.hop===0){p.warte=1.2+rnd()*2;p.zx=p.x;p.zz=p.z;p.h=Math.atan2(k.x-p.x,k.z-p.z);}}
  else if(kv>5&&d<5+kv*.42){const fx=(k.vx||0)/kv,fz=(k.vz||0)/kv,vor=dx*fx+dz*fz,seit=dx*fz-dz*fx;if(vor>-1&&Math.abs(seit)<3.6){const s=seit>=0?1:-1;p.vx=fz*s*8.5;p.vz=-fx*s*8.5;p.hop=.55;p.h=Math.atan2(p.vx,p.vz);E.push(['huch',p]);}}
  else if(d<9&&kv<=5){p.geh=0;p.h+=dreh(Math.atan2(-dx,-dz),p.h)*Math.min(1,dt*5);p.froh=Math.max(p.froh,.3);}
  else if(p.warte>0){p.warte-=dt;p.geh=0;if(p.warte<=0){for(let v=0;v<8;v++){const a=rnd()*TAU,r=4+rnd()*11,x=p.hx+Math.sin(a)*r,z=p.hz+Math.cos(a)*r;if(frei(x,z,1.2)&&frei((x+p.x)/2,(z+p.z)/2,1.2)){p.zx=x;p.zz=z;break;}}}}
  else{const zx=p.zx-p.x,zz=p.zz-p.z,l=hyp(zx,zz);if(l<.3){p.warte=1.5+rnd()*6;const q=L.find(o=>o!==p&&hyp(o.x-p.x,o.z-p.z)<4.5);if(q)p.h=Math.atan2(q.x-p.x,q.z-p.z);p.geh=0;}else{p.h+=dreh(Math.atan2(zx,zz),p.h)*Math.min(1,dt*6);p.geh=1;const x=p.x+Math.sin(p.h)*1.7*dt,z=p.z+Math.cos(p.h)*1.7*dt;if(frei(x,z,.5)){p.x=x;p.z=z;}else{p.warte=.5;p.zx=p.hx;p.zz=p.hz;}}}
  const e=hyp(p.x-k.x,p.z-k.z)||.01;if(e<2.1&&(k.y||0)<2){p.x=k.x+(p.x-k.x)/e*2.1;p.z=k.z+(p.z-k.z)/e*2.1;}}
 return E;}
