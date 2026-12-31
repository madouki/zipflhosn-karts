// R155 Riesenkuh Resi: Rumpf, Bein, Kopf mit Almabtrieb-Kranz, Glocke, Schwanz -> assets/kuh.glb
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
const B=(x,y,z,w,h,d,c,ry=0)=>F(new THREE.BoxGeometry(w,h,d).rotateY(ry).translate(x,y+h/2,z),c),K=(x,y,z,r,c,sx=1,sy=1,sz=1,n=10)=>F(new THREE.SphereGeometry(r,n,Math.ceil(n*.7)).scale(sx,sy,sz).translate(x,y,z),c);
const alle=(name,l)=>{const g=mergeGeometries(l.map(q=>{for(const k of Object.keys(q.attributes))if(k!=='position'&&k!=='color')q.deleteAttribute(k);return q;}));raus(name,[...g.attributes.position.array],[...g.attributes.color.array],'eigen');};
const Z=(x,y,z,r0,r1,h,c,n=12)=>F(new THREE.CylinderGeometry(r1,r0,h,n).translate(x,y+h/2,z),c);
// Farbe leicht streuen, damit Laub und Fels nicht nach Plastik aussehen
const streu=(g,k)=>{const c=g.attributes.color,p=g.attributes.position;for(let i=0;i<c.count;i+=3){const f=1+(rn()-.5)*k;for(let j=0;j<3;j++)c.setXYZ(i+j,c.getX(i+j)*f,c.getY(i+j)*f,c.getZ(i+j)*f);}return g;};
const klump=(x,y,z,r,c,sx,sy,sz,k=.28)=>{const g=new THREE.IcosahedronGeometry(r,1),p=g.attributes.position,m=new Map();for(let i=0;i<p.count;i++){const q=[p.getX(i),p.getY(i),p.getZ(i)].map(v=>v.toFixed(2)).join();if(!m.has(q))m.set(q,1+(rn()-.5)*k);const f=m.get(q);p.setXYZ(i,p.getX(i)*f*sx+x,p.getY(i)*f*sy+y,p.getZ(i)*f*sz+z);}return streu(F(g,c),.16);};
const KN=[0xf6ead0,0xe9d8b4,0xfbf3e0],SCH=0xc9ae80,DK=0x4a3626;
// Knochen entlang einer Kurve, Dicke je Stuetzpunkt
function knochen(P,R,c,n=8,m=14,fl=1){const k=new THREE.CatmullRomCurve3(P.map(p=>new THREE.Vector3(...p))),g=new THREE.TubeGeometry(k,m,1,n,false),p=g.attributes.position,q=new THREE.Vector3(),z=new THREE.Vector3();for(let i=0;i<=m;i++){const u=i/m,a=u*(R.length-1),j=Math.min(R.length-2,Math.floor(a)),r=R[j]+(R[j+1]-R[j])*(a-j);k.getPointAt(u,z);for(let b=0;b<=n;b++){const e=i*(n+1)+b;q.fromBufferAttribute(p,e).sub(z).multiplyScalar(r);q.z*=fl;q.add(z);p.setXYZ(e,q.x,q.y,q.z);}}return streu(F(g,c),.06);}
const zahn=(x,y,z,h,r,ab,c=0xfffaf0)=>F(new THREE.ConeGeometry(r,h,6).rotateX(ab?Math.PI:0).translate(x,y+(ab?-h/2:h/2),z),c);
const WE=0xfbf1de,BR=0xa4532a,RO=0xf0a59a,HO=0xe9d9b0,HU=0x3a2c28,LE=0x6b3a1c,GO=0xf0b93a;
// Fleckvieh: Ecke braun, wenn sie in einem Fleck liegt, mit weichem Rand
const fleck=(g,L)=>{g=F(g,WE);const p=g.attributes.position,c=g.attributes.color,b=new THREE.Color(BR);const w=new THREE.Color(WE);for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i);let k=0;for(const [a,e,f,r] of L)k=Math.max(k,r-Math.hypot(x-a,(y-e)*1.1,z-f)-Math.sin(z*1.3+y*.9)*.45-Math.sin(x*1.7-z)*.3);k=Math.min(1,Math.max(0,k*2.6));c.setXYZ(i,w.r+(b.r-w.r)*k,w.g+(b.g-w.g)*k,w.b+(b.b-w.b)*k);}return g;};
const KU=(x,y,z,r,sx,sy,sz,L,n=26)=>fleck(new THREE.SphereGeometry(r,n,Math.ceil(n*.7)).scale(sx,sy,sz).translate(x,y,z),L);
const blume=(l,x,y,z,r,c)=>{for(let k=0;k<5;k++){const a=k*1.2566;l.push(K(x+Math.cos(a)*r*.8,y+Math.sin(a)*r*.8,z,r*.55,c,1,1,.5,6));}l.push(K(x,y,z+r*.2,r*.5,0xffd23f,1,1,.7,6));};
// Rumpf: Blick +z, Boden y=0, Bauch bei etwa 11,5
{const FL=[[7,21,4,5.2],[-7,23,-5,6],[-6.5,18,8,3.6],[6.5,17,-9,4.2],[2,27,-8,3.6],[0,27,9,3.4],[7.5,23,-3,2.2]],l=[KU(0,19.4,0,8,1.1,.95,1.75,FL,56),KU(0,20.4,8.4,7,1.28,.98,.92,FL,42),KU(0,20.2,-8.8,7.3,1.24,.95,.9,FL,42)];
 l.push(K(0,12.6,-5.6,3.5,RO,1.15,.85,1.1,18));for(const [x,z] of [[-1.7,-4.2],[1.7,-4.2],[-1.7,-7],[1.7,-7]])l.push(Z(x,8.5,z,.75,.5,2.6,0xe58f86,9),K(x,8.6,z,.52,0xe58f86,1,.8,1,8));
 alle('KH_Koerper',l);}
// Bein: Huf im Ursprung, oben steckt es im Rumpf
{const FL=[[0,18,0,5.2],[.6,9.6,1,1.9]];const b=knochen([[0,1.6,0],[-.1,5.2,-.2],[-.3,8.6,.3],[-1,12.5,0],[-2.6,16.5,0],[-4.2,19.6,0],[-4.6,20.6,0]],[1.75,1.35,1.75,2.2,3,2.4,.1],WE,18,34);const l=[fleck(b,FL),F(new THREE.LatheGeometry([[0,0],[2.5,0],[2.45,.5],[1.75,2.3],[0,2.4]].map(q=>new THREE.Vector2(...q)),18),HU),B(0,0,2.2,.35,1.7,.7,0x1c1412),F(new THREE.TorusGeometry(1.75,.32,6,16).rotateX(Math.PI/2).translate(0,2.45,0),0xf6e6c8)];alle('KH_Bein',l);}
// Kopf samt Hals: Drehpunkt am Halsansatz
{const FL=[[2.6,10.4,8.4,2.7],[-3.6,9.6,5.6,3],[1.5,3.4,0,3.6],[-3,5.6,3,2.2]],l=[fleck(knochen([[0,-2.4,-3.4],[0,2,.6],[0,6,3.4],[0,9,5.6]],[5.2,4.7,4,3.4],WE,18,20),FL)];const hals=l.splice(0);l.push(KU(0,9.4,7.6,4.3,1.02,1,1.05,FL,28),KU(0,7,11.2,3.3,1.02,.9,1.05,[],22),K(0,5.9,13.1,3.1,RO,1.18,.82,.8,20),K(0,3.9,11.9,2.1,WE,1.1,.55,1.05,14));
 for(const q of [-1,1]){l.push(K(q*1.35,6.5,15.35,.62,0x9c4a48,1,1.2,.5,9),K(q*2.35,11.2,10.3,1.35,0xffffff,.95,1.2,.7,14),K(q*2.4,11.1,11,.78,0x4a2a16,1,1.2,.5,11),K(q*2.4,11.1,11.35,.46,0x120c0a,1,1.2,.45,9),K(q*2.75,11.75,11.45,.2,0xffffff,1,1,.5,6));
  l.push(knochen([[q*1.2,12.5,10.6],[q*2.4,13,10.6],[q*3.6,12.3,9.8]],[.2,.42,.18],0x5a2c16,7,7));for(let w=0;w<3;w++)l.push(F(new THREE.ConeGeometry(.12,1,4).rotateZ(-q*(.5+w*.35)).translate(q*(2.6+w*.5),12.65-w*.18,11.1),0x2a1a14));
  l.push(knochen([[q*3.4,10.8,6.6],[q*6,11.2,6.4],[q*8.2,9.9,6.6]],[1,1.75,.5],BR,12,12,.45),knochen([[q*3.9,10.7,7.1],[q*6,11,7],[q*7.4,10.1,7.1]],[.6,1.1,.3],RO,9,9,.35));
  l.push(knochen([[q*2,12.8,6.8],[q*4.4,14.4,6.8],[q*5.2,17,7],[q*4.4,19,7.6]],[1.05,.9,.65,.12],HO,11,16),knochen([[q*5.2,16.6,6.95],[q*5.05,17.8,7.2],[q*4.4,19.05,7.6]],[.74,.5,.1],0x6a5136,9,8));}
 l.push(knochen([[-2.2,5,14.9],[0,4.3,15.6],[2.2,5,14.9]],[.14,.24,.14],0x8c3f3e,6,10));
 // Almabtrieb-Kranz
 l.push(knochen([[-4.2,12.2,7.4],[-2.6,14.2,8],[0,14.9,8.3],[2.6,14.2,8],[4.2,12.2,7.4]],[.7,1.05,1.15,1.05,.7],0x2f7d3a,9,22));const fb=[0xe23b3b,0xffffff,0x3f6fe0,0xffffff,0xe23b3b,0xf07fb0,0xe23b3b,0xffffff,0x3f6fe0];for(let i=0;i<9;i++){const u=(i-4)/4;blume(l,u*4,14.95-u*u*2.7,9.4-u*u*.9,i===4?1.15:.85,fb[i]);}
 for(const g of l)g.translate(0,-9,-6.4).rotateX(.42).translate(0,9,6.4);
 // Halsband, quer zum Hals
 const band=g=>g.rotateX(-1.03).translate(0,1.7,.4);hals.push(band(F(new THREE.TorusGeometry(5.1,.85,8,34),LE)));for(let i=0;i<13;i++){const a=(i-6)*.36;hals.push(band(K(Math.sin(a)*5.85,-Math.cos(a)*5.85,0,.42,GO,1,1,1,7)));}l.push(...hals);
 alle('KH_Kopf',l);}
// Glocke: Aufhaengung im Ursprung
{const l=[F(new THREE.LatheGeometry([[0,-.6],[1.1,-.7],[1.9,-1.3],[2.2,-2.6],[2.5,-4.1],[3.1,-5],[2.85,-5.05],[2.3,-4.2],[0,-3.6]].map(q=>new THREE.Vector2(...q)),26),GO),F(new THREE.TorusGeometry(2.33,.2,6,26).rotateX(Math.PI/2).translate(0,-3.1,0),0xc9322e),F(new THREE.TorusGeometry(.75,.28,7,14).translate(0,-.2,0),0x8a5a1c),K(0,-5.2,0,.75,0x7a4e18,1,1,1,10)];alle('KH_Glocke',l);}
// Schwanz: Ansatz im Ursprung, haengt
{const l=[knochen([[0,0,0],[0,.8,-2],[0,-2.5,-3.4],[0,-7,-3.2],[0,-9.6,-3]],[1,.8,.6,.5,.45],WE,9,20),knochen([[0,-9.2,-3],[0,-11,-3],[0,-13.4,-2.8]],[.6,1.3,.1],BR,9,10)];alle('KH_Schwanz',l);}
const O=new URL('../../assets/kuh.glb',import.meta.url).pathname;await new NodeIO().write(O,doc);console.log(fs.statSync(O).size);
