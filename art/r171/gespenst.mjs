// R171 Riesengespenst des Geisterhauses -> assets/gespenst.glb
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
const W0=0xf4f6ff,W1=0xc4ccf4,W2=0x8f9ae0,LI=0x5a3fb8,DU=0x241448,GN=0x2f7a45,GD=0xffc94a,RO=0xff8fb8,TU=0x7ff0dc;
// Leintuch: Glocke mit Falten, vorn und hinten ein Maul ausgespart. Vorderseite z=-
{const l=[],pos=[],col=[],n=140,m=48,H=33,a=new THREE.Color(W0),b=new THREE.Color(W1),c2=new THREE.Color(W2),P=(i,j)=>{const w=i/n*Math.PI*2,v=j/m,y=-.6+v*H,r=v<.62?1-.16*v:Math.sqrt(Math.max(0,1-((v-.62)/.38)**2))*.9,f=1+(1-v)**1.6*.1*Math.sin(w*11)+(1-v)**2*.05*Math.sin(w*5+1);return [Math.sin(w)*14*r*f,y+(j===0?.7*Math.sin(w*11):0),-Math.cos(w)*12*r*f];},F0=v=>a.clone().lerp(b,Math.max(0,.75-v*1.4)).lerp(c2,Math.max(0,.35-v)*.8);
 const tor=(x,y)=>y<9.1-Math.max(0,Math.abs(x)-3)**2*.27&&Math.abs(x)<6.95;
 for(let i=0;i<n;i++)for(let j=0;j<m;j++){const q=[P(i,j),P(i+1,j),P(i+1,j+1),P(i,j+1)],mx=(q[0][0]+q[2][0])/2,my=(q[0][1]+q[2][1])/2;if(Math.abs(q[0][2])>5&&tor(mx,my))continue;const x0=F0(j/m),x1=F0((j+1)/m);for(const [k,cc] of [[0,x0],[1,x0],[2,x1],[0,x0],[2,x1],[3,x1]]){pos.push(...q[k]);col.push(cc.r,cc.g,cc.b);}}
 const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setAttribute('color',new THREE.Float32BufferAttribute(col,3));l.push(g);
 // Tunnel: innen violett mit Rippen
 const bo=[];for(let i=0;i<=16;i++){const w=Math.PI*(1-i/16);bo.push([Math.cos(w)*7.3,Math.max(-.8,Math.sin(w)*9.3)]);}bo.unshift([-7.3,-1]);bo.push([7.3,-1]);
 const tp=[],tc=[];for(let i=0;i<bo.length-1;i++)for(let k=0;k<8;k++){const z0=-11.6+k*2.9,z1=z0+2.9,cc=new THREE.Color(k%2?0x3a2478:DU),A=[...bo[i],z0],B=[...bo[i+1],z0],C=[...bo[i+1],z1],D=[...bo[i],z1];for(const q of [A,B,C,A,C,D]){tp.push(...q);tc.push(cc.r,cc.g,cc.b);}}
 const t=new THREE.BufferGeometry();t.setAttribute('position',new THREE.Float32BufferAttribute(tp,3));t.setAttribute('color',new THREE.Float32BufferAttribute(tc,3));l.push(t);
 // Lippen
 for(const z of [-11.7,11.7])l.push(knochen(bo.map(p=>[p[0]*1.02,p[1]*1.02,z]),[.95,.95],LI,10,40));
 // Gesicht
 for(const q of [-1,1]){l.push(KU(q*4.4,19.2,-10.2,3.3,0x160f34,.82,1.25,.42,28),KU(q*3.6,20.8,-11.5,1.05,0xffffff,1,1,.4,14),KU(q*5.2,17.6,-11.3,.5,0xffffff,1,1,.4,10),KU(q*8.3,14.2,-9.4,2,RO,1.1,.62,.4,16),knochen([[q*2.4,24.4,-9.6],[q*4.6,25.6,-9],[q*7.2,24.6,-7.6]],[.4,.85,.3],LI,9,14),
  // Aermchen
  knochen([[q*12.2,15,-3],[q*16.4,17.4,-6.4],[q*18.6,21,-9]],[3,2.5,1.9],W0,16,16),KU(q*18.9,22,-9.6,2.3,W0,1,1,1,16));for(let k=-1;k<2;k++)l.push(knochen([[q*19+k*1.1,23.2,-10],[q*19.2+k*1.9,25.6,-10.8]],[.75,.45],W0,8,6));}
 // Zaehnchen oben
 for(const q of [-1,1])l.push(F(new THREE.ConeGeometry(1,2.6,8).rotateX(Math.PI).translate(q*2.2,8,-11.6),0xfffdf0));
 // Hut
 for(const g of [F(new THREE.CylinderGeometry(8.2,8.6,1,36),GN),F(new THREE.CylinderGeometry(4.2,5.8,5.4,32).translate(0,2.9,0),0x39925a),F(new THREE.CylinderGeometry(5.72,5.95,1.3,32).translate(0,1,0),GD),knochen([[4.6,1.6,.4],[6.4,6.4,.2],[5.6,11,-.6]],[.5,1.6,.15],0xf4f0ea,10,16)]){g.rotateZ(-.16).rotateX(-.08).translate(.6,33,0);l.push(g);}
 alle('GE_Geist',l);}
{const l=[],bo=[];for(let i=0;i<=16;i++){const w=Math.PI*(1-i/16);bo.push([Math.cos(w)*6.9,Math.max(-.5,Math.sin(w)*8.9)]);}for(let k=0;k<4;k++)l.push(knochen(bo.map(p=>[p[0],p[1],-8.6+k*5.8]),[.22,.22],TU,6,34));alle('GE_Licht',l);}
const O=process.env.ZIEL||new URL('../../assets/gespenst.glb',import.meta.url).pathname;await new NodeIO().write(O,doc);console.log(fs.statSync(O).size);
