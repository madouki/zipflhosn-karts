// R169 Lindwurm der Lava-Feste -> assets/lindwurm.glb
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
const HA=0x7a2438,HB=0x9c3040,BA=0xf0b45a,BB=0xd8923e,GD=0xffc94a,SW=0x1c1330,HO=0xf6e2b8,GN=0x2f7a45,WS=0xfff6e6,SP=0x4a1630;
const KU=(x,y,z,r,c,sx=1,sy=1,sz=1,n=18)=>F(new THREE.SphereGeometry(r,n,Math.ceil(n*.7)).scale(sx,sy,sz).translate(x,y,z),c);
// Leib entlang einer Kurve: Schuppenbaender in zwei Rottoenen, Bauchplatten, Rueckenkamm
function leib(P,R,o={}){const l=[],k=new THREE.CatmullRomCurve3(P.map(p=>new THREE.Vector3(...p))),m=o.m||46,n=20,rad=u=>{const a=u*(R.length-1),j=Math.min(R.length-2,Math.floor(a));return R[j]+(R[j+1]-R[j])*(a-j);};
 l.push(knochen(P,R,HA,n,m));
 for(let i=1;i<m*.62;i++){const u=i/(m*.62),p=k.getPointAt(u),t=k.getTangentAt(u),r=rad(u),q=new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0,0,1),t);
  l.push(F(new THREE.TorusGeometry(r*.985,r*.075,6,26).applyQuaternion(q).translate(p.x,p.y,p.z),i%2?HB:HA));
  // Bauch zeigt zur Innenseite der Kruemmung
  const oben=new THREE.Vector3(0,1,0).addScaledVector(t,-t.y);if(oben.lengthSq()<.02)oben.set(o.aus||1,0,0);oben.normalize();if(o.dreh&&Math.abs(t.y)>.6)oben.set(o.dreh,0,0).addScaledVector(t,-t.x*o.dreh).normalize();
  const bq=new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(new THREE.Vector3().crossVectors(oben,t).normalize(),oben,t));
  l.push(F(new THREE.SphereGeometry(1,14,8).scale(r*.72,r*.3,r*.34).translate(0,-r*.82,0).applyQuaternion(bq).translate(p.x,p.y,p.z),i%2?BA:BB));
  if(i%2){const h=r*(.75+.35*Math.sin(u*Math.PI));l.push(F(new THREE.ConeGeometry(r*.42,h*1.5,7).scale(.42,1,1).rotateX(-.45).translate(0,r*.92+h*.5,0).applyQuaternion(bq).translate(p.x,p.y,p.z),i%4===1?GD:BB));}}
 return l;}
// Hals: aus dem Lavasee bei x=+36 herauf, im Bogen ueber die Bahn; Kopf haengt bei (0,17,-4)
const HP=[[37,-9,16],[36,4,15],[32,17,12],[23,26.5,8],[12,29,4],[4,26,1.5],[.5,21.5,-1]],HR=[5.6,5.3,4.9,4.4,3.9,3.5,3.3];
alle('LI_Hals',leib(HP,HR,{dreh:1}));
// Buckel und Schwanz weiter draussen
alle('LI_Buckel',[...leib([[-12,-8,0],[-9,1,0],[0,6.5,0],[9,1,0],[12,-8,0]],[4.4,4.6,4.9,4.5,4.2],{m:30,dreh:0,aus:1})]);
{const P=[[0,-6,0],[1,4,0],[5,12,0],[3,18,0],[-3,20,0]],l=leib(P,[3.4,2.8,2,1.2,.6],{m:30,dreh:1});for(const q of [-1,1])l.push(F(new THREE.ConeGeometry(2.1,4.6,5).scale(1,1,.3).rotateZ(1.1+q*.55).translate(-4.6,20.4+q*1.3,0),GD));alle('LI_Schwanz',l);}
// Kopf: Ursprung am Genick, schaut nach -z und leicht nach unten
{const l=[KU(0,0,0,4.1,HA,1.02,.95,1.05,28),KU(0,-.2,-5.2,3.1,HB,1.06,.72,1.35,26),KU(0,.9,-8,1.5,HA,1.45,.75,.8,18)];
 for(const q of [-1,1]){l.push(KU(q*1.35,1.7,-8.6,.95,HB,1,.9,1,14),
  KU(q*2.3,2.9,-3.1,1.95,WS,.85,1.12,.95,22),KU(q*2.55,2.8,-4.3,1.15,0xffb020,.75,1.12,.62,16),KU(q*2.6,2.75,-4.85,.6,SW,.5,1.3,.4,12),KU(q*2.8,3.25,-5,.22,0xffffff,1,1,.6,8),
  knochen([[q*.9,4.2,-5],[q*2.4,5.1,-4.4],[q*4.1,5,-2.6]],[.35,.75,.3],SP,9,14),
  // Hoerner
  knochen([[q*2.4,3,1.2],[q*4.2,6,3.6],[q*4.4,9.4,4.4],[q*3.2,11.6,3.2]],[1.15,.95,.62,.1],HO,11,20),
  knochen([[q*3.5,.4,1],[q*5.8,.8,3],[q*7.4,2.4,4.4]],[.9,.6,.08],HO,9,12),
  // Backenkamm und Oberzaehne
  F(new THREE.ConeGeometry(1.2,4,5).scale(.35,1,1).rotateX(1.2).rotateZ(-q*.9).translate(q*4,-1.2,2.2),GD),knochen([[q*2.7,-1.6,-7.4],[q*2.75,-2.8,-7.7],[q*2.6,-4,-7.9]],[.5,.36,.05],WS,7,6),knochen([[q*2.8,-1.5,-5],[q*2.85,-2.4,-5.1],[q*2.7,-3.2,-5.2]],[.38,.28,.05],WS,7,6),
  // Schnauzbart
  knochen([[q*.5,-.3,-9.6],[q*2.6,-.9,-9.7],[q*4.6,-.4,-9.2],[q*6,1.2,-8.4]],[.75,.8,.5,.06],0xf4ead2,10,16));}
 for(let i=0;i<4;i++)l.push(F(new THREE.ConeGeometry(.75,2.6,6).scale(.4,1,1).rotateX(.5).translate(0,4.6-i*.55,1.6+i*1.1),GD));
 {const h=[F(new THREE.CylinderGeometry(2.9,3.1,.4,26),GN),F(new THREE.CylinderGeometry(1.35,2,2,24).translate(0,1.1,0),0x39925a),F(new THREE.CylinderGeometry(1.98,2.06,.5,24).translate(0,.4,0),GD),knochen([[1.6,.6,.2],[2.4,2.6,0],[2,4.4,-.3]],[.2,.6,.06],0xf4ead2,8,10)];for(const g of h){g.scale(1.25,1.25,1.25).rotateZ(-.1).rotateX(.1).translate(0,6.1,-.6);l.push(g);}}
 alle('LI_Kopf',l);}
// Unterkiefer: Gelenk bei (0,-1.2,-1.4)
{const l=[KU(0,-.9,-3.9,2.75,HB,1,.42,1.5,22),KU(0,-1.3,-3.6,2.5,BA,.9,.4,1.4,20)];for(const q of [-1,1]){l.push(knochen([[q*2.1,-.4,-6.6],[q*2.2,.8,-6.8],[q*2,1.9,-6.9]],[.42,.32,.05],WS,7,6));}l.push(knochen([[0,-1.8,-6.6],[0,-3.4,-7.4],[0,-5,-7]],[.8,.6,.05],0xf4ead2,9,10));alle('LI_Kiefer',l);}
// Was leuchtet: Rachen, Nuestern, Halsglut
alle('LI_Glut',[KU(0,-1.2,-4.4,2.2,0xffd45a,.95,.5,1.35,16),KU(0,-1.2,-6.6,1.3,0xfff2b0,.95,.55,1,12),KU(-1.4,1.75,-9.4,.4,0xff8a2a,1,1,.6,8),KU(1.4,1.75,-9.4,.4,0xff8a2a,1,1,.6,8)]);
{const P=[],k=new THREE.IcosahedronGeometry(1,1);alle('LI_Ball',[F(k,0xffffff)]);}
const O=process.env.ZIEL||new URL('../../assets/lindwurm.glb',import.meta.url).pathname;await new NodeIO().write(O,doc);console.log(fs.statSync(O).size);
