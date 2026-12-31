// R168 Schildwächter des Riesendoms -> assets/waechter.glb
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
const WS=0xf6f1ea,GR=0xd9d2ce,BL=0x1f5fc4,BD=0x16458f,GD=0xf0b429,HA=0xf2c9a8,SW=0x1c1330,RT=0xc4303a,ST=0xc9d2e0;
const KU=(x,y,z,r,c,sx=1,sy=1,sz=1,n=18)=>F(new THREE.SphereGeometry(r,n,Math.ceil(n*.7)).scale(sx,sy,sz).translate(x,y,z),c);
const CY=(x,y,z,r0,r1,h,c,n=26)=>F(new THREE.CylinderGeometry(r1,r0,h,n).translate(x,y+h/2,z),c);
const TO=(x,y,z,r,d,c,sx=1,sz=1,n=36)=>F(new THREE.TorusGeometry(r,d,8,n).rotateX(Math.PI/2).scale(sx,1,sz).translate(x,y,z),c);
// Ursprung zwischen den Fuessen, Gesicht nach -z. Beine bei x=+-14.5, Schritt 17 m hoch
{const l=[];
 for(const q of [-1,1]){const x=q*14.5;l.push(KU(x,.9,-2.2,3.6,GR,1,.62,1.75,22),TO(x,1.7,0,3.35,.35,GD),
  knochen([[x,1.6,0],[x*.99,7,-.2],[x*.94,11.4,-.7],[x*.82,16,0],[x*.52,21.5,0]],[2.9,2.7,3,3.6,4.6],WS,16,20),
  KU(x*.945,11.2,-2.3,2.5,GD,1,1.15,.7,18),KU(x*.945,11.2,-3.7,1,BL,1,1.1,.5,12),TO(x*.985,6.4,0,2.9,.32,GD),
  // Rockschoesse
  knochen([[q*5.5,24,-3.8],[q*7.6,20.5,-4.6],[q*8.6,17.4,-4.2]],[3,3.4,1.6],BL,20,18,.45),knochen([[q*5.5,24,3.8],[q*7.6,20,4.6],[q*8.4,16.6,4.2]],[3,3.4,1.6],BD,20,18,.45));}
 // Leib
 l.push(KU(0,24,0,8.4,WS,1.02,.62,.72,30),TO(0,25.6,0,8,.75,GD,1.02,.74),KU(0,25.6,-6.2,1.7,GD,1.2,1,.5,18),KU(0,25.6,-7,.8,RT,1,1,.5,12));
 l.push(KU(0,31.5,0,9.4,WS,1.05,.86,.76,34),KU(0,32.4,-1.2,8.6,BL,.72,.84,.78,28));
 // Stern auf der Brust
 {const sh=new THREE.Shape();for(let i=0;i<16;i++){const a=i/16*Math.PI*2+Math.PI/2,r=i%2?1.5:3.3;sh[i?'lineTo':'moveTo'](Math.cos(a)*r,Math.sin(a)*r);}l.push(F(new THREE.ExtrudeGeometry(sh,{depth:.8,bevelEnabled:true,bevelSize:.18,bevelThickness:.18,bevelSegments:2}).translate(0,32.6,-8.8),GD));}
 for(const q of [-1,1])l.push(KU(q*10.4,36.4,0,4.4,WS,1.05,.86,1,24),TO(q*10.4,35,0,4.3,.4,GD),KU(q*10.4,40,0,1,GD,1,1.3,1,12));
 // Umhang
 l.push(knochen([[0,38,5],[0,31,7.6],[0,24.5,8.6],[0,18.5,10.4]],[5.5,8.6,9.4,10.2],BL,24,22,.22),knochen([[-6,38.6,1.5],[0,39.2,4.6],[6,38.6,1.5]],[1.5,2,1.5],BD,10,14));
 // Kopf mit offenem Visier, Bart und Krone
 l.push(CY(0,37.6,0,3.6,3.2,2.6,GR,22),KU(0,43.4,0,5.4,WS,1,1.06,1,32),KU(0,42.8,-2,4.5,HA,.94,.92,.85,28));
 for(const q of [-1,1]){l.push(KU(q*1.75,43.8,-5.2,1.15,0xffffff,1,1.2,.5,18),KU(q*1.55,43.6,-5.72,.62,BL,1,1.2,.4,14),KU(q*1.5,43.5,-5.92,.36,0x140d14,1,1.2,.3,12),KU(q*1.75,44,-6,.17,0xffffff,1,1,.5,8),knochen([[q*.6,45.6,-5.1],[q*1.9,46,-5],[q*3.2,45.3,-4.4]],[.25,.45,.2],0xf4f0ea,8,10),KU(q*3,42,-4.7,.8,0xf08a80,1.1,.7,.4,12),
  knochen([[0,41.6,-6],[q*1.7,41.1,-6.1],[q*3.4,41.6,-5.3],[q*4.4,42.8,-4.3]],[.75,.85,.6,.08],0xfaf6f0,10,16),knochen([[q*4.6,45.4,-1.5],[q*5.1,42,-2.4],[q*4,38.8,-2.8]],[.8,1,.5],GD,10,12));}
 l.push(KU(0,42.4,-6.2,.85,0xf0a890,1,.9,.9,14),knochen([[0,40.9,-5.4],[0,38,-6.4],[0,34.8,-7.4]],[3,2.5,.3],0xfaf6f0,14,18,.6));
 l.push(CY(0,47,0,4.5,4.9,2.2,GD,26),TO(0,47.2,0,4.6,.4,GD));for(let i=0;i<8;i++){const a=i/8*Math.PI*2,x=Math.cos(a)*4.7,z=Math.sin(a)*4.7;l.push(F(new THREE.ConeGeometry(1.1,3.2,8).translate(x,50.4,z),GD),KU(x,52.2,z,.5,i%2?RT:BL,1,1,1,8));}
 alle('WA_Koerper',l);}
// Arm: Ursprung Schulter, haengt nach vorn unten, Faust bei (3.4,-13.5,-9). Zweiter Arm wird gespiegelt gebaut
for(const [n,q] of [['WA_ArmL',-1],['WA_ArmR',1]])alle(n,[knochen([[0,0,0],[q*2.4,-5,-1.2],[q*3.4,-8.2,-3.4]],[2.9,2.6,2.4],WS,14,14),KU(q*3.4,-8.2,-3.2,2.6,GD,1,1,1,18),knochen([[q*3.4,-8.4,-3.6],[q*3.5,-11.2,-6.4],[q*3.4,-13.2,-8.6]],[2.2,2.5,2],WS,14,12),TO(q*3.45,-12.2,-7.4,2.2,.35,GD),KU(q*3.4,-14,-9.2,2.2,GR,1,1,1.05,16),KU(q*3.4-.4*q,-14.2,-11,.8,GR,2.2,1.1,.8,12)]);
// Schild: liegt flach, Ursprung Mitte, Oberseite y=.25
{const l=[CY(0,-.25,0,6.9,6.7,.42,GD,48),CY(0,-.1,0,6,5.9,.32,BL,48),CY(0,0,0,2.45,2.4,.26,WS,32),TO(0,.2,0,6.45,.2,GD),TO(0,.2,0,2.45,.14,GD)];
 for(let i=0;i<8;i++){const a=i/8*Math.PI*2;l.push(F(new THREE.BoxGeometry(.7,.12,3.1).translate(0,.24,4.25).rotateY(a),i%2?GD:WS),KU(Math.sin(a+.39)*6.4,.2,Math.cos(a+.39)*6.4,.42,i%2?RT:WS,1,.5,1,10));}
 for(let i=0;i<5;i++)l.push(F(new THREE.ConeGeometry(.8,2.3,4).rotateX(Math.PI/2).scale(1,.12,1).translate(0,.29,1.15).rotateY(i/5*Math.PI*2),GD));
 for(const q of [-1,1])l.push(F(new THREE.TorusGeometry(.75,.24,8,16).translate(q*6.2,.55,-1.5),GD));
 l.push(KU(0,-.3,0,5.8,GR,1,.16,1,26));alle('WA_Schild',l);}
alle('WA_Glied',[F(new THREE.TorusGeometry(.42,.15,6,12).scale(1,1.5,1),GD)]);
const O=process.env.ZIEL||new URL('../../assets/waechter.glb',import.meta.url).pathname;await new NodeIO().write(O,doc);console.log(fs.statSync(O).size);
