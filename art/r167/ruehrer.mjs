// R167 Rührgustl, die Küchenmaschine von Schoko-Matsch -> assets/ruehrer.glb
import fs from 'fs';import * as THREE from 'three';import {mergeGeometries} from 'three/examples/jsm/utils/BufferGeometryUtils.js';import {Document,NodeIO} from '@gltf-transform/core';
const doc=new Document(),buf=doc.createBuffer(),sc=doc.createScene(),mt=doc.createMaterial('VKLack').setRoughnessFactor(.8).setMetallicFactor(0).setDoubleSided(true);
let S0=7;const rn=()=>(S0=(S0*16807)%2147483647)/2147483647;
function raus(name,p,c,info='',zusatz){let g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));g.setAttribute('color',new THREE.Float32BufferAttribute(c,3));if(zusatz)g=mergeGeometries([g,...zusatz.map(q=>{q=q.index?q.toNonIndexed():q;for(const k of Object.keys(q.attributes))if(k!=='position'&&k!=='color')q.deleteAttribute(k);return q;})]);
 const P=g.attributes.position,C=g.attributes.color,N=P.count,fn=[],bei=new Map(),K=i=>Math.round(P.getX(i)*300)+','+Math.round(P.getY(i)*300)+','+Math.round(P.getZ(i)*300),a=new THREE.Vector3(),b=new THREE.Vector3(),d=new THREE.Vector3();
 for(let i=0;i<N;i+=3){a.fromBufferAttribute(P,i);b.fromBufferAttribute(P,i+1).sub(a);d.fromBufferAttribute(P,i+2).sub(a);const n=b.cross(d).clone(),l=n.length();fn.push({n:n.clone().normalize(),l});for(let k=0;k<3;k++){const q=K(i+k);(bei.get(q)||bei.set(q,[]).get(q)).push(i/3);}}
 const pos=[],nor=[],col=[],ind=[],vm=new Map();for(let i=0;i<N;i++){const f=fn[i/3|0],n=new THREE.Vector3();for(const j of bei.get(K(i)))if(fn[j].n.dot(f.n)>.72)n.addScaledVector(fn[j].n,fn[j].l);n.normalize();if(!isFinite(n.x)||n.lengthSq()<.1)n.set(0,1,0);const k=K(i)+'|'+[n.x,n.y,n.z,C.getX(i)*2,C.getY(i)*2,C.getZ(i)*2].map(x=>Math.round(x*40)).join();let v=vm.get(k);if(v===undefined){v=pos.length/3;vm.set(k,v);pos.push(P.getX(i),P.getY(i),P.getZ(i));nor.push(n.x,n.y,n.z);col.push(Math.min(1,C.getX(i)),Math.min(1,C.getY(i)),Math.min(1,C.getZ(i)),1);}ind.push(v);}
 const A=(t,a)=>doc.createAccessor().setType(t).setArray(a).setBuffer(buf),U=new Uint8Array(col.map((x,i)=>Math.round(x*255)));const pr=doc.createPrimitive().setAttribute('POSITION',A('VEC3',new Float32Array(pos))).setAttribute('NORMAL',A('VEC3',new Float32Array(nor))).setAttribute('COLOR_0',A('VEC4',U).setNormalized(true)).setIndices(A('SCALAR',pos.length/3<65535?new Uint16Array(ind):new Uint32Array(ind))).setMaterial(mt);
 sc.addChild(doc.createNode(name).setMesh(doc.createMesh(name).addPrimitive(pr)));let bx=[1e9,1e9,1e9,-1e9,-1e9,-1e9];for(let i=0;i<pos.length;i++){bx[i%3]=Math.min(bx[i%3],pos[i]);bx[i%3+3]=Math.max(bx[i%3+3],pos[i]);}
 console.log(name,info,'>',ind.length/3,'Dreiecke',pos.length/3,'Ecken',bx.map(x=>x.toFixed(1)).join(' '));}
const F=(g,c)=>{g=g.index?g.toNonIndexed():g;const q=new THREE.Color(c),a=new Float32Array(g.attributes.position.count*3);for(let i=0;i<a.length;i+=3){a[i]=q.r;a[i+1]=q.g;a[i+2]=q.b;}g.setAttribute('color',new THREE.BufferAttribute(a,3));return g;};
const B=(x,y,z,w,h,d,c,ry=0)=>F(new THREE.BoxGeometry(w,h,d).rotateY(ry).translate(x,y+h/2,z),c),K=(x,y,z,r,c,sx=1,sy=1,sz=1,n=10)=>F(new THREE.SphereGeometry(r,n=Math.max(7,Math.round(n*.75)),Math.ceil(n*.7)).scale(sx,sy,sz).translate(x,y,z),c);
const alle=(name,l)=>{const g=mergeGeometries(l.map(q=>{for(const k of Object.keys(q.attributes))if(k!=='position'&&k!=='color')q.deleteAttribute(k);return q;}));raus(name,[...g.attributes.position.array],[...g.attributes.color.array],'eigen');};
const Z=(x,y,z,r0,r1,h,c,n=12)=>F(new THREE.CylinderGeometry(r1,r0,h,n).translate(x,y+h/2,z),c);
// Farbe leicht streuen, damit Laub und Fels nicht nach Plastik aussehen
const streu=(g,k)=>{const c=g.attributes.color,p=g.attributes.position;for(let i=0;i<c.count;i+=3){const f=1+(rn()-.5)*k;for(let j=0;j<3;j++)c.setXYZ(i+j,c.getX(i+j)*f,c.getY(i+j)*f,c.getZ(i+j)*f);}return g;};
const klump=(x,y,z,r,c,sx,sy,sz,k=.28)=>{const g=new THREE.IcosahedronGeometry(r,1),p=g.attributes.position,m=new Map();for(let i=0;i<p.count;i++){const q=[p.getX(i),p.getY(i),p.getZ(i)].map(v=>v.toFixed(2)).join();if(!m.has(q))m.set(q,1+(rn()-.5)*k);const f=m.get(q);p.setXYZ(i,p.getX(i)*f*sx+x,p.getY(i)*f*sy+y,p.getZ(i)*f*sz+z);}return streu(F(g,c),.16);};
const KN=[0xf6ead0,0xe9d8b4,0xfbf3e0],SCH=0xc9ae80,DK=0x4a3626;
// Knochen entlang einer Kurve, Dicke je Stuetzpunkt
function knochen(P,R,c,n=8,m=14,fl=1){const k=new THREE.CatmullRomCurve3(P.map(p=>new THREE.Vector3(...p))),g=new THREE.TubeGeometry(k,m,1,n,false),p=g.attributes.position,q=new THREE.Vector3(),z=new THREE.Vector3();for(let i=0;i<=m;i++){const u=i/m,a=u*(R.length-1),j=Math.min(R.length-2,Math.floor(a)),r=R[j]+(R[j+1]-R[j])*(a-j);k.getPointAt(u,z);for(let b=0;b<=n;b++){const e=i*(n+1)+b;q.fromBufferAttribute(p,e).sub(z).multiplyScalar(r);q.z*=fl;q.add(z);p.setXYZ(e,q.x,q.y,q.z);}}return streu(F(g,c),.06);}
const zahn=(x,y,z,h,r,ab,c=0xfffaf0)=>F(new THREE.ConeGeometry(r,h,6).rotateX(ab?Math.PI:0).translate(x,y+(ab?-h/2:h/2),z),c);
const MI=0x7fdcc8,MD=0x4fb8a4,CR=0xfff4e2,GD=0xffc94a,SW=0x1c1330,ST=0xd8dee8,SD=0x9aa6b8,SK=0x5a2c16,RS=0xff7fb8,WS=0xffffff;
const KU=(x,y,z,r,c,sx=1,sy=1,sz=1,n=18)=>F(new THREE.SphereGeometry(r,n,Math.ceil(n*.7)).scale(sx,sy,sz).translate(x,y,z),c);
const CY=(x,y,z,r0,r1,h,c,n=28)=>F(new THREE.CylinderGeometry(r1,r0,h,n).translate(x,y+h/2,z),c);
const TO=(x,y,z,r,d,c,sx=1,sz=1)=>F(new THREE.TorusGeometry(r,d,8,40).rotateX(Math.PI/2).scale(sx,1,sz).translate(x,y,z),c);
// Kuechenmaschine: Ursprung = Feldmitte am Boden, Saeule bei x=-33, Gesicht nach -z
{const l=[],X=-33;
 l.push(F(new THREE.CylinderGeometry(8.4,9.4,2.6,40).scale(1,1,1.05).translate(X,.6,0),MD),TO(X,1.9,0,8.4,.42,CR,1,1.05));
 for(const a of [.7,2.3,3.9,5.5])l.push(KU(X+Math.cos(a)*7.6,-.6,Math.sin(a)*7.9,1.6,SW,1,.7,1,12));
 // Saeule schwingt nach vorn zum Kopf
 l.push(knochen([[X,1.5,0],[X-1,9,0],[X-.5,16,0],[X+3,22,0],[X+9,25,0]],[6.8,5.6,5.2,5.6,6],MI,24,26,.92));
 l.push(knochen([[X+5.2,3,-4.4],[X+4,9,-4.5],[X+4.6,16,-4.4]],[.3,.5,.3],CR,8,14));
 // Drehknopf mit Skala
 l.push(F(new THREE.CylinderGeometry(2.5,2.7,.9,28).rotateX(Math.PI/2).translate(X-.4,9.6,-5.4),CR),F(new THREE.CylinderGeometry(1.5,1.7,1,20).rotateX(Math.PI/2).translate(X-.4,9.6,-5.9),RS),F(new THREE.BoxGeometry(.4,1.6,.3).rotateZ(-.5).translate(X-.2,10,-6.5),WS));
 // Kopf: langes Ei quer ueber der Bahn
 l.push(KU(-9,25.4,0,1,MI,23,7.6,7.2,44),TO(12.2,25.4,0,1,.001,GD));
 l.push(F(new THREE.TorusGeometry(6.35,.42,8,44).scale(1.05,1.12,1).rotateY(Math.PI/2).translate(1.5,25.4,0),CR),F(new THREE.TorusGeometry(5.5,.42,8,44).scale(1.05,1.12,1).rotateY(Math.PI/2).translate(5.2,25.4,0),CR));
 l.push(KU(13.4,25.4,0,1.7,GD,.8,1,1,18));
 // Nabe unten
 l.push(CY(0,17.2,0,6.6,6,2.6,ST,40),TO(0,17.4,0,6.6,.35,SD));
 // Gesicht
 const z=-6.6,fx=-8.5;for(const q of [-1,1]){l.push(KU(fx+q*3.4,26.9,z+.5,2.7,WS,1,1.15,.5,26),KU(fx+q*3.1,26.2,z-.7,1.5,0x7a4322,1,1.15,.36,20),KU(fx+q*3,26,z-1.12,.86,0x140d14,1,1.15,.3,16),KU(fx+q*3.6,27.2,z-1.25,.4,WS,1,1,.4,10),knochen([[fx+q*1.4,30.6,z+1],[fx+q*3.6,31.4,z+1],[fx+q*5.9,30.2,z+1]],[.4,.7,.3],SK,8,12),KU(fx+q*6.6,23.6,z+.3,1.5,0xff9ab8,1.15,.7,.35,16),
  knochen([[fx,23.3,z-.9],[fx+q*2.4,22.3,z-1.1],[fx+q*4.6,22.7,z-.8],[fx+q*6,24.2,z-.4]],[1,1.15,.8,.12],SK,12,18));}
 l.push(KU(fx,24.4,z-.8,1.15,RS,1.1,.9,.9,18),KU(fx,21.3,z-.1,1.2,0x7a1f3a,1.3,.75,.4,16));
 // Kochmuetze
 l.push(CY(-10,31.4,0,4.6,4.8,3.6,WS,36),TO(-10,31.7,0,4.75,.3,RS));for(let i=0;i<8;i++){const a=i/8*Math.PI*2;l.push(KU(-10+Math.cos(a)*3.7,36.6,Math.sin(a)*3.7,2.7,WS,1,.95,1,16));}l.push(KU(-10,38,0,3.9,WS,1,.85,1,20));
 // Schokoladenspritzer auf dem Kopf
 for(const [x,y,s] of [[-24,20.8,1.1],[-20,21.8,.7],[2.8,21.4,.9],[-27,26,.6]])l.push(KU(x,y,-6.2*Math.sqrt(Math.max(.05,1-((x+9)/23)**2-((y-25.4)/7.6)**2)),s,SK,1.2,1,.5,10));
 alle('RU_Maschine',l);}
// Drehteller mit Ausleger, Besen haengt bei x=9.5
alle('RU_Teller',[CY(0,15.7,0,5.4,6.2,1.7,SD,36),F(new THREE.BoxGeometry(12.5,1.5,3.4).translate(5,15.5,0),ST),F(new THREE.CylinderGeometry(2.3,2.3,2.4,24).translate(9.5,15,0),GD),KU(0,15.6,0,1.6,GD,1,.6,1,16)]);
// Schneebesen, Ursprung Boden, dreht um y
{const l=[CY(0,10.6,0,1,.9,4.4,ST,20),CY(0,10,0,2.1,1.7,1.7,SD,24),TO(0,10.2,0,2.1,.24,GD)];
 for(let i=0;i<6;i++){const P=[];for(const [r,y] of [[1.6,10.4],[2.5,8.6],[4,5.6],[4.6,3],[3.7,.95],[1.9,.35],[0,.2],[-1.9,.35],[-3.7,.95],[-4.6,3],[-4,5.6],[-2.5,8.6],[-1.6,10.4]])P.push([r,y,0]);const g=knochen(P,Array(13).fill(.26),i%2?ST:0xf0f4fa,7,44);l.push(g.rotateY(i*Math.PI/6));}
 // Teig haengt im Besen
 l.push(klump(0,3,0,2.5,SK,1,1.15,1),klump(.8,5.4,.4,1.4,0x7a4322,1,1.2,1),TO(0,.35,0,4.3,.65,SK),TO(0,.25,0,5.6,.4,0x7a4322));alle('RU_Besen',l);}
const O=process.env.ZIEL||new URL('../../assets/ruehrer.glb',import.meta.url).pathname;await new NodeIO().write(O,doc);console.log(fs.statSync(O).size);
