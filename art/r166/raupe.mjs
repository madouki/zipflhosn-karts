// R166 Riesenraupe des Neon-Pilzwalds: Glieder, Leuchtpunkte, Kopf, Schwanz -> assets/raupe.glb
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
const RO=0xff4fa3,OR=0xffa23a,LI=0x8f5bff,TU=0x2fd6c4,CR=0xfff1d6,GD=0xffc94a,SW=0x1c1330,LE=0x7a4320,GN=0x2f7a45;
const KU=(x,y,z,r,c,sx=1,sy=1,sz=1,n=18)=>F(new THREE.SphereGeometry(r,n,Math.ceil(n*.7)).scale(sx,sy,sz).translate(x,y,z),c);
// Haferlschuh: Sohle, Kappe, Schaft, Wollsocke
const schuh=(z)=>{const y=-4.5;return [KU(0,y+.55,z,1.25,LE,1,.72,1.35,12),F(new THREE.BoxGeometry(2.3,.35,3.3).translate(0,y+.12,z),0x2a1710),F(new THREE.CylinderGeometry(.85,.95,1.2,10).translate(0,y+1.5,z),CR),F(new THREE.TorusGeometry(.92,.24,6,12).rotateX(Math.PI/2).translate(0,y+1.95,z),GN)];};
// Leibglied, x = laengs zum Leib. Zwei Farben, im Spiel abwechselnd
for(const [name,a,b] of [['RA_GliedA',RO,OR],['RA_GliedB',LI,TU]]){const l=[KU(0,0,0,4.5,a,.78,.96,1,34),KU(0,-.75,0,4.3,b,.8,.82,.86,18)];
 for(const s of [-1,1]){l.push(F(new THREE.TorusGeometry(4.12,.34,7,30).rotateY(Math.PI/2).scale(1,.96,1).translate(s*1.35,0,0),b));l.push(...schuh(s*2.7));}
 for(let i=0;i<7;i++){const w=-1.15+i*.385;l.push(knochen([[0,Math.cos(w)*4.2,Math.sin(w)*4.4],[.25,Math.cos(w)*4.95,Math.sin(w)*5.1],[-.15,Math.cos(w)*5.5,Math.sin(w)*5.75]],[.55,.4,.05],b,7,6));}alle(name,l);}
// Falte zwischen zwei Gliedern
alle('RA_Falte',[KU(0,0,0,3.75,0xffd98a,1,.95,1,24)]);
// Leuchtpunkte, im Spiel ohne Schatten hell
{const l=[];for(const s of [-1,1]){l.push(KU(0,1.1,s*4.18,.95,0xb8fff0,.8,1,.4,12),KU(0,-1.35,s*4.02,.55,0xfff2a8,.8,1,.4,10),KU(0,3.2,s*2.95,.6,0xfff2a8,.8,.7,.6,10));}l.push(KU(0,-4.05,0,1.5,0xb8fff0,.7,.25,1,14));alle('RA_Licht',l);}
// Kopf, schaut nach +z
{const l=[KU(0,0,0,6.4,TU,1,.95,.92,34),KU(0,-1.9,2.2,4.9,0xa8f5e2,1.02,.72,.86,28)];
 for(const q of [-1,1]){l.push(KU(q*2.45,1.7,4.7,2.05,0xffffff,1,1.18,.62,24),KU(q*2.2,1.55,5.75,1.15,0x7a3df0,1,1.18,.42,18),KU(q*2.1,1.5,6.12,.68,0x140d14,1,1.18,.34,14),KU(q*2.55,2.15,6.3,.32,0xffffff,1,1,.5,9),
  knochen([[q*1,4.7,5],[q*2.6,5.15,4.9],[q*4.2,4.4,4.2]],[.3,.5,.2],SW,8,12),KU(q*4.25,-1.15,4.3,1.15,0xff7fb8,1.1,.72,.4,14),
  // Fuehler
  knochen([[q*2.6,4.6,.6],[q*4.4,8.4,1],[q*6.6,10.2,2.4]],[.42,.3,.24],LI,8,12),
  // Kieferzangen
  knochen([[q*1.7,-3.2,5.5],[q*1.9,-4.4,6.4],[q*.6,-4.9,6.8]],[.6,.5,.12],CR,8,10));}
 l.push(KU(0,-.55,6.15,.75,0xff5f9e,1.2,.85,.8,14),knochen([[-2.6,-2,5.9],[-1.3,-2.9,6.3],[0,-3.15,6.4],[1.3,-2.9,6.3],[2.6,-2,5.9]],[.16,.3,.34,.3,.16],0x6a1840,8,18));
 // Halskrause aus Blaettern
 for(let i=0;i<14;i++){const w=i/14*Math.PI*2;l.push(F(new THREE.SphereGeometry(1.5,8,6).scale(.75,1.35,.28).rotateX(-.5).translate(0,6.1,-2.6).rotateZ(w),i%2?GN:0x4fae5e));}
 // Trachtenhut, leicht schief
 {const h=[F(new THREE.CylinderGeometry(5.1,5.4,.6,30),GN),F(new THREE.CylinderGeometry(2.5,3.5,3.2,28).translate(0,1.7,0),0x39925a),F(new THREE.CylinderGeometry(3.46,3.6,.75,28).translate(0,.62,0),GD),knochen([[2.9,1,.4],[4,4,.2],[3.5,6.8,-.2]],[.3,.95,.1],CR,8,12),KU(3.1,.9,.9,.6,RO,1,1,.7,10)];for(const g of h){g.rotateZ(-.16).rotateX(-.1).translate(-.5,5.7,-.3);l.push(g);}}
 alle('RA_Kopf',l);}
{const l=[];for(const q of [-1,1])l.push(KU(q*6.8,10.6,2.5,1.25,0xfff2a8,1,1,1,16));alle('RA_Laterne',l);}
// Schwanzende mit Troddel
alle('RA_Schwanz',[KU(0,0,0,3.2,RO,1.25,.9,.9,20),knochen([[-2.5,.4,0],[-5.4,2.2,0],[-7.4,5,0]],[1.6,.9,.25],OR,10,14),KU(-7.6,5.6,0,1.1,GD,1,1,1,12)]);
const O=process.env.ZIEL||new URL('../../assets/raupe.glb',import.meta.url).pathname;await new NodeIO().write(O,doc);console.log(fs.statSync(O).size);
