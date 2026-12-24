import test from 'node:test';import assert from 'node:assert/strict';
import {HG,hoehenweg,wegAt,huegelListe,huegelH,huegelS,huegelAb,feldweg,rallyeTore} from './huegel.mjs';
const W=hoehenweg(),H=huegelListe(W);
test('Hoehenweg: geschlossen, gleichmaessig, keine engen Kurven',()=>{const n=W.length;assert.ok(W.L>1500&&W.L<2400);for(let i=0;i<n;i++){const p=W[i],q=W[(i+1)%n],l=Math.hypot(q.x-p.x,q.z-p.z);assert.ok(l>3&&l<5);const da=Math.abs(Math.atan2(Math.sin(q.a-p.a),Math.cos(q.a-p.a)));assert.ok(l/Math.max(da,1e-6)>40,'Radius '+l/da);}});
test('Hoehenweg und Huegel bleiben von der Arena weg',()=>{const [x,z,r]=HG.arena;for(const p of W)assert.ok(Math.hypot(p.x-x,p.z-z)>r+18);for(const q of H)assert.ok(Math.hypot(q.x-x,q.z-z)>r+q.r+4,JSON.stringify(q));});
test('Huegel: am Rand flach, oben Hoehe h, nie zu steil',()=>{for(const q of H){assert.ok(huegelH([q],q.x+q.r,q.z)<1e-9);assert.ok(Math.abs(huegelH([q],q.x,q.z)-q.h)<1e-9);}
 for(const q of H)for(let a=0;a<6.28;a+=.4)for(let u=0;u<1;u+=.05){const x=q.x+Math.cos(a)*q.r*u,z=q.z+Math.sin(a)*q.r*u;assert.ok(Math.abs(huegelS(H,x,z,Math.cos(a),Math.sin(a)))<.5);}});
test('Steigung passt zur Hoehe',()=>{const q=H[1],x=q.x+9,z=q.z-6,e=.01;assert.ok(Math.abs((huegelH(H,x+e,z)-huegelH(H,x-e,z))/(2*e)-huegelS(H,x,z,1,0))<1e-3);});
test('Kleine Kuppen auf dem Weg heben ab, grosse nur mit Turbo oder gar nicht',()=>{const lift=(q,v)=>{for(let s=-q.r;s<q.r;s+=.5){const p=wegAt(W,q.s+s);if(huegelAb(H,p.x,p.z,Math.sin(p.a)*v,Math.cos(p.a)*v))return true;}return false;};
 const weg=H.filter(q=>q.s!==undefined);assert.ok(weg.filter(q=>lift(q,31)).length>=6);assert.ok(weg.every(q=>!lift(q,15)));assert.ok(weg.some(q=>!lift(q,31)));});
test('Feldweg endet genau an den Enden',()=>{const A={x:10,z:5},B={x:200,z:90},f=feldweg(A,B,.1);assert.ok(Math.hypot(f[0].x-10,f[0].z-5)<1e-9);assert.ok(Math.hypot(f.at(-1).x-200,f.at(-1).z-90)<1e-6);});
test('Rallye: Tore aufsteigend, letztes nach halber Runde',()=>{const t=rallyeTore(W,100);assert.equal(t.length,8);assert.ok(Math.abs(t.at(-1).s-100-W.L/2)<1e-6);});
import {kuestenweg,kuesteR,huegelAussen} from './huegel.mjs';
test('Hinterland: Kuestenstrasse geschlossen, zwischen Ring und Strand, Huegel auf der Insel',()=>{const K=kuestenweg(),a=K[0],b=K.at(-1);assert.ok(Math.hypot(a.x-b.x,a.z-b.z)<7);for(let i=0;i<6.3;i+=.05)assert.ok(kuesteR(i)>770&&kuesteR(i)<900);
 for(const q of huegelAussen(K)){assert.ok(Math.hypot(q.x,q.z)+q.r<1012);assert.ok(q.h/q.r<.31);}});
