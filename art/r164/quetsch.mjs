// R164 Riesen-Quetschkommode der Bierstrasse: Balgfalte, Gehaeuse mit Gesicht, hinteres Gehaeuse -> assets/quetsch.glb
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
const RT=0xc4202f,DR=0xd8432f,CR=0xfff1d6,GD=0xffc94a,SW=0x241a22,PE=0xf6e4c6,BL=0x2f6fd0;
const KU=(x,y,z,r,c,sx,sy,sz,n=20)=>F(new THREE.SphereGeometry(r,n,Math.ceil(n*.7)).scale(sx,sy,sz).translate(x,y,z),c);
// Umriss eines Torbogens: von (-w,0) hoch, ueber runde Ecken, hinunter nach (w,0)
const bogen=(w,h,r,n=9)=>{const p=[[-w,0],[-w,(h-r)*.5],[-w,h-r]];for(let i=1;i<=n;i++){const a=Math.PI-i/n*Math.PI/2;p.push([-w+r+Math.cos(a)*r,h-r+Math.sin(a)*r]);}p.push([0,h]);for(let i=0;i<=n;i++){const a=Math.PI/2-i/n*Math.PI/2;p.push([w-r+Math.cos(a)*r,h-r+Math.sin(a)*r]);}p.push([w,(h-r)*.5],[w,0]);return p;};
const rohr=(P,z,r,c,n=8)=>F(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(P.map(q=>new THREE.Vector3(q[0],q[1],z)),false,'catmullrom',.1),60,r,n,false),c);
// Balgfalte: innen eng, aussen Grat bei z=0; Laenge 1 (z -0.5..0.5), wird im Spiel laengs gestreckt
{const I=bogen(12.6,14,5),A=bogen(17,19.4,7),pos=[],col=[],a=new THREE.Color(RT),b=new THREE.Color(DR),g=new THREE.Color(GD);
 const tri=(p,q,r,c)=>{pos.push(...p,...q,...r);for(let i=0;i<3;i++)col.push(c.r,c.g,c.b);},vier=(p,q,r,s,c)=>{tri(p,q,r,c);tri(p,r,s,c);};
 const M=(p,q,k)=>[p[0]+(q[0]-p[0])*k,p[1]+(q[1]-p[1])*k];
 for(let i=0;i<I.length-1;i++){const i0=I[i],i1=I[i+1],a0=A[i],a1=A[i+1],m0=M(i0,a0,.86),m1=M(i1,a1,.86);for(const s of [-1,1]){const n0=M(i0,a0,.07),n1=M(i1,a1,.07);vier([...i0,s*.5],[...i1,s*.5],[...n1,s*.465],[...n0,s*.465],g);vier([...n0,s*.465],[...n1,s*.465],[...m1,s*.07],[...m0,s*.07],s<0?a:b);vier([...m0,s*.07],[...m1,s*.07],[...a1,0],[...a0,0],g);}}
 const q=new THREE.BufferGeometry();q.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));q.setAttribute('color',new THREE.Float32BufferAttribute(col,3));alle('QU_Falte',[q]);}
// Gehaeuse: dicker Torbogen. Vorn (z=-) das Gesicht, die Oeffnung ist der Mund
const platte=(w,h,r,wi,hi,ri,t,c)=>{const o=bogen(w,h,r),i=bogen(wi,hi,ri).reverse(),s=new THREE.Shape([...o,...i].map(p=>new THREE.Vector2(...p)));return F(new THREE.ExtrudeGeometry(s,{depth:t,bevelEnabled:true,bevelSize:.35,bevelThickness:.35,bevelSegments:3,curveSegments:10}).translate(0,0,-t/2),c);};
const grund=()=>{const l=[platte(20.5,25,7.5,11.9,13.2,5,5,RT)];for(const z of [-3,3])l.push(rohr(bogen(20.1,24.6,7.2),z,.42,GD),rohr(bogen(12.3,13.6,5.1),z,.42,GD));for(const s of [-1,1])l.push(KU(s*16.2,-.2,0,1,SW,4.6,1.2,3.4,18));return l;};
{const l=grund(),z=-3.1;
 // Klaviertasten links, Bassknoepfe rechts
 for(let i=0;i<9;i++){const y=2.6+i*1.72;l.push(B(16.2,y,z,6.4,1.5,.7,PE));}for(const i of [0,1,3,4,5,7]){l.push(B(17.6,2.6+i*1.72+1.05,z-.35,3.6,1.1,.8,SW));}
 for(let i=0;i<7;i++)for(let k=0;k<3;k++)l.push(KU(-13.8-k*2.4,3.4+i*2.15+(k%2)*.7,z,.72,k===1?GD:PE,1,1,.6,12));
 // Gesicht
 for(const q of [-1,1]){l.push(KU(q*5,19.2,z,2.5,0xffffff,1,1.12,.45,24),KU(q*4.6,18.9,z-1,1.3,0x3a78c8,1,1.12,.35,18),KU(q*4.5,18.8,z-1.35,.72,0x140d14,1,1.15,.3,14),KU(q*4.9,19.6,z-1.55,.32,0xffffff,1,1,.4,9),knochen([[q*2.2,22.2,z-.4],[q*5,23,z-.6],[q*7.8,21.8,z-.4]],[.45,.75,.35],SW,9,14),KU(q*9.2,16.4,z,1.5,0xff7f86,1.1,.7,.35,16));
  // Schnurrbart ueber dem Mund
  l.push(knochen([[0,15.4,z-.7],[q*3.4,14.3,z-1.1],[q*7,14.6,z-1],[q*9.6,16.6,z-.6]],[1.15,1.35,1,.12],0x5a2f16,12,22));}
 l.push(KU(0,16.6,z-1.1,1.35,0xe2404a,1.1,.9,.9,18));
 // Hut mit Gamsbart
 l.push(F(new THREE.CylinderGeometry(9.4,9.8,1.1,36).translate(0,26.1,0),0x2f6a3a),F(new THREE.CylinderGeometry(4.6,6.3,5.6,32).translate(0,29.2,0),0x37803f),F(new THREE.CylinderGeometry(6.25,6.45,1.3,32).translate(0,27.3,0),GD),knochen([[5.4,28,-1.5],[7,32,-1.8],[6.4,36.5,-1.2]],[.5,1.5,.15],0xf4ead2,10,16),KU(5.6,27.8,-2.6,.9,RT,1,1,.7,12));
 alle('QU_Vorn',l);}
{const l=grund(),z=3.1;for(let i=0;i<8;i++)for(const s of [-1,1])l.push(B(s*16.2,3+i*2,z,6,.75,.5,GD));const st=(x,y,r,c)=>{for(let k=0;k<6;k++){const a=k/6*Math.PI*2;l.push(KU(x+Math.cos(a)*r,y+Math.sin(a)*r,z,r*.62,c,1,1,.4,12));}l.push(KU(x,y,z+.2,r*.6,GD,1,1,.5,12));};st(0,19.4,2,PE);st(-6.6,19,1.4,PE);st(6.6,19,1.4,PE);alle('QU_Hinten',l);}
const O=new URL('../../assets/quetsch.glb',import.meta.url).pathname;await new NodeIO().write(O,doc);console.log(fs.statSync(O).size);
