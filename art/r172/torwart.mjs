// R172 Riesentorwart im Stadion von Kaisersleise -> assets/torwart.glb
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
const KU=(x,y,z,r,c,sx=1,sy=1,sz=1,n=18)=>F(new THREE.SphereGeometry(r,n,Math.ceil(n*.7)).scale(sx,sy,sz).translate(x,y,z),c);
const RT=0xd8262e,RD=0x9c1820,WS=0xfff6ea,SW=0x1c1330,GD=0xffc94a,GE=0xffe14a,GD2=0xe0a820,HU=0xf4ead2,ST=0xf2f4f8;
// Tor mit Netz, Ursprung Mitte der Torlinie
{const l=[],h=14,b=12.8;for(const q of [-1,1])l.push(F(new THREE.CylinderGeometry(.55,.55,h+.5,14).translate(q*b,h/2,0),ST),F(new THREE.CylinderGeometry(.3,.3,14.6,8).rotateX(.38).translate(q*b,h/2-.2,2.7),ST));l.push(F(new THREE.CylinderGeometry(.55,.55,b*2+1.1,14).rotateZ(Math.PI/2).translate(0,h,0),ST));
 for(const q of [-1,1])for(let k=1;k<9;k++)l.push(F(new THREE.BoxGeometry(.14,.14,5.4*k/9).translate(q*b,h-k*1.55,2.7*k/9),WS));
 for(let k=0;k<17;k++)l.push(F(new THREE.BoxGeometry(.14,.14,3.4).rotateX(.0).translate(-b+k*1.6,h-.1,1.7),WS));alle('TW_Tor',l);}
// Leib: Ursprung an den Sohlen, 12 m bis zum Scheitel; Gesicht nach -z
{const l=[];l.push(KU(0,8.6,0,3.5,RT,1.05,1.12,.78,28),KU(0,5.7,0,2.9,WS,1.08,.72,.82,24),F(new THREE.TorusGeometry(2.75,.35,8,30).rotateX(Math.PI/2).scale(1.05,1,.8).translate(0,6.4,0),SW),
  KU(0,14,0,3.4,RT,1,.98,.92,30),KU(0,13,-1.7,2.4,0xe8504a,1.05,.72,.7,22),F(new THREE.TorusGeometry(2.1,.55,8,26).rotateX(Math.PI/2).scale(1,1,.85).translate(0,11.2,0),WS));
 // Rueckennummer 1 vorn und hinten
 for(const z of [-2.95,2.95]){l.push(F(new THREE.BoxGeometry(.8,2.9,.3).translate(0,8.8,z),WS),F(new THREE.BoxGeometry(1.1,.6,.3).rotateZ(z<0?-.7:.7).translate(z<0?.55:-.55,9.9,z),WS),F(new THREE.BoxGeometry(2,.55,.3).translate(0,7.3,z),WS));}
 for(const q of [-1,1]){l.push(KU(q*1.25,14.9,-2.75,1,WS,.9,1.12,.55,20),KU(q*1.1,14.75,-3.25,.52,0x2f9a4a,.9,1.15,.4,14),KU(q*1.08,14.7,-3.42,.3,SW,.9,1.15,.35,10),KU(q*1.3,15.05,-3.5,.13,0xffffff,1,1,.5,8),knochen([[q*.4,16.05,-3],[q*1.4,16.5,-2.9],[q*2.6,16.4,-2.2]],[.24,.42,.16],SW,8,10),KU(q*2.2,13.2,-2.5,.7,0xff8a7a,1.1,.7,.4,12),
   knochen([[q*1.6,16.6,-.4],[q*2.7,18.4,-.7],[q*2.5,20.2,-1.4],[q*1.6,21,-1.8]],[.85,.7,.45,.08],HU,10,16),F(new THREE.ConeGeometry(.95,2.4,8).scale(1,1,.5).rotateZ(-q*1.2).translate(q*3.7,14.6,.2),RD),
   knochen([[q*.2,12.7,-3.75],[q*1.2,12.45,-3.75],[q*2.2,12.9,-3.2],[q*2.7,13.6,-2.7]],[.38,.44,.3,.05],SW,9,12));}
 l.push(KU(0,13.5,-3.35,.62,0xff6a5a,1,.9,.8,14),knochen([[0,12,-3.1],[0,10.9,-3.5],[0,10.1,-3.4]],[.6,.42,.06],SW,9,8));
 // Schwanz mit Pfeilspitze
 l.push(knochen([[0,6,2.2],[-1.6,5,4.6],[-4,6.4,5.6],[-5.4,9,5.4]],[.55,.45,.4,.36],RD,9,22),F(new THREE.ConeGeometry(1.15,2.1,4).scale(1,1,.35).rotateZ(.35).translate(-5.9,10.3,5.4),RD));
 // Hut
 for(const g of [F(new THREE.CylinderGeometry(2.3,2.45,.35,24),0x2f7a45),F(new THREE.CylinderGeometry(1.1,1.6,1.6,22).translate(0,.85,0),0x39925a),F(new THREE.CylinderGeometry(1.58,1.66,.4,22).translate(0,.3,0),GD)]){g.rotateZ(-.1).translate(0,17.1,-.2);l.push(g);}
 alle('TW_Leib',l);}
// Bein: Ursprung Huefte (y=5.2)
for(const [n,q] of [['TW_BeinL',-1],['TW_BeinR',1]])alle(n,[knochen([[0,0,0],[q*.4,-1.9,-.3],[q*.5,-3.9,.1]],[1.35,1.05,.85],RT,14,12),knochen([[q*.44,-2.6,-.12],[q*.5,-4,.05]],[1.12,.95],WS,14,6),F(new THREE.TorusGeometry(1.12,.16,6,18).rotateX(Math.PI/2).translate(q*.44,-2.6,-.12),RD),KU(q*.55,-4.75,-.7,1.05,SW,.95,.62,1.75,18),KU(q*.55,-4.95,-2,.7,GD,1,.55,.8,12)]);
// Arm: Ursprung Schulter, zeigt nach oben aussen, dicker Torwarthandschuh
for(const [n,q] of [['TW_ArmL',-1],['TW_ArmR',1]]){const l=[knochen([[0,0,0],[q*1.7,1.4,-.4],[q*2.4,3.8,-1]],[1.35,1.1,.95],RT,14,14),F(new THREE.TorusGeometry(1.05,.22,6,18).rotateX(1.4).translate(q*2.35,3.5,-.9),WS),KU(q*2.6,5.4,-1.3,1.55,GE,1,1.15,.62,18),KU(q*2.6,5.2,-1.95,1,WS,1,1.05,.4,14)];for(let k=0;k<4;k++)l.push(knochen([[q*2.6+(k-1.5)*.72,6.4,-1.35],[q*2.6+(k-1.5)*.95,8.3-Math.abs(k-1.5)*.25,-1.5]],[.5,.44],k%2?GE:GD2,9,6));l.push(knochen([[q*1.4,5,-1.4],[q*.35,6.2,-1.6]],[.52,.42],GD2,9,6));alle(n,l);}
const O=process.env.ZIEL||new URL('../../assets/torwart.glb',import.meta.url).pathname;await new NodeIO().write(O,doc);console.log(fs.statSync(O).size);
