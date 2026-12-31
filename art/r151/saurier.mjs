// R151 Riesensaurier im Goldrausch-Canyon: Schaedel, Unterkiefer, Rippenpaar, Schwanzwirbel -> assets/saurier.glb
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
// Rippenpaar mit Wirbel: 51 m weit, 24 m hoch, Fuesse im Boden
{const l=[];for(const q of [-1,1]){l.push(knochen([[q*1.2,21.6,0],[q*9,23.4,.3],[q*18,20,.8],[q*24.4,12,1],[q*25.6,4,.6],[q*24.6,-3,0]],[1.6,1.75,1.65,1.5,1.3,1],KN[q>0?0:1],8,18));}
 l.push(K(0,21.4,0,2.9,KN[2],1.15,.95,1.3,10),knochen([[0,22.5,0],[0,26,-.8],[0,28.6,-2.4]],[1.1,.8,.25],KN[1],7,8));for(const q of [-1,1])l.push(knochen([[q*1.6,22,0],[q*4.4,24.2,-.6]],[.9,.35],KN[1],7,6));l.push(Z(0,21.4,0,1.5,1.5,.1,SCH,8));alle('SA_Rippe',l);}
// Schwanzwirbel
{const l=[K(0,0,0,1.5,KN[0],1,.9,1.35,9),knochen([[0,.6,0],[0,2.7,-.8]],[.8,.2],KN[1],6,6)];for(const q of [-1,1])l.push(knochen([[q*.8,0,0],[q*3,.5,-.5]],[.6,.2],KN[1],6,6));alle('SA_Wirbel',l);}
// Oberschaedel: Drehpunkt hinten am Kiefergelenk (0,0,0); Schnauze zeigt nach +z, 26 m lang
{const l=[];for(const q of [-1,1]){
  l.push(knochen([[q*6.6,-.4,0],[q*8.6,-1.8,7],[q*8.4,-2.6,15],[q*6,-2.8,22],[q*1.2,-2.8,25.4]],[1.5,1.5,1.35,1.4,1.5],KN[0],8,20));       // Oberkieferrand
  l.push(knochen([[q*6.2,.4,0],[q*7,4.8,1.6],[q*6.2,7.6,5]],[1.7,1.3,1.2],KN[1],8,10),knochen([[q*6.2,7.6,5],[q*5.6,8,10],[q*4.8,5.6,14.5],[q*3.4,2.4,20],[q*1.4,-.4,25]],[1.35,1.5,1.3,1.2,1.3],KN[2],8,18));
  l.push(knochen([[q*8.2,-1.4,9.4],[q*7.6,2.6,9.8],[q*5.6,7.4,10]],[1.1,.9,1.1],KN[0],8,10),knochen([[q*7.8,-2,15.6],[q*6.6,1.4,15.2],[q*4.6,5,14.8]],[1,.8,1],KN[1],8,10));
  l.push(K(q*7.2,4.6,6.6,2.5,DK,.5,1,1.05,12),K(q*8.3,4.6,6.9,.75,0xffb52e,.5,1,1,8),K(q*4.3,4.6,21.4,1.05,DK,.8,.8,1.2,8),K(q*7.7,2.2,13,1.5,DK,.4,.8,1.5,9));   // Augenhoehle mit Glutpunkt, Nasenloch
  l.push(F(new THREE.ConeGeometry(1.1,3.2,6).rotateZ(-q*.5).translate(q*5.9,10.2,8.6),KN[1]));
  for(let i=0;i<9;i++){const u=i/8,z=5+u*17,x=q*(8.5-Math.pow(u,2.4)*2.3);l.push(zahn(x,-3,z,1.9+(i%3)*.75,.62,true));}
  l.push(zahn(q*3.7,-3.6,24.1,3.3,.7,true),zahn(q*1.3,-3.8,25.4,2.7,.6,true));}
 // Schale: Querschnitte vom Hinterkopf bis zur Schnauze, innen hohl
 {const Q=[[-2.2,5.2,-.6,7],[1,6.6,-.6,10.2],[5,8.2,-1.2,11.6],[9,8.6,-1.8,11.4],[12.5,8.5,-2.2,9.6],[16,8.1,-2.5,8.2],[19.5,7,-2.7,7],[22.6,5.4,-2.8,5.6],[24.8,3.2,-2.8,3.8],[26,1,-2.7,1.4]],m=14,pos=[],V=(q,j)=>{const a=j/m*Math.PI,[z,w,y,h]=q;return [Math.cos(a)*w*(1-.12*Math.sin(a)),y+(h-y)*Math.pow(Math.sin(a),.72)*(1-.05*Math.cos(a*6)),z];};
  for(let i=0;i<Q.length-1;i++)for(let j=0;j<m;j++){const A=V(Q[i],j),B1=V(Q[i],j+1),C=V(Q[i+1],j),D=V(Q[i+1],j+1);pos.push(...A,...C,...B1,...B1,...C,...D);}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));l.push(streu(F(g,KN[0]),.05));l.push(knochen([[0,11.2,2],[0,11.7,8],[0,8.6,15.5],[0,6,22]],[.7,1,.8,.4],KN[2],7,12));}
 for(const [a,b,c,d] of [[-3,11.1,4,1.2],[2,9,12.6,1],[2.6,11.3,5,.8]])l.push(knochen([[a,b,c],[a+d,b+.1,c+1.6],[a+d*.3,b-.2,c+3.2]],[.14,.18,.1],DK,5,6));alle('SA_Schaedel',l);}
// Unterkiefer liegt halb im Sand, vorn offen
{const l=[];for(const q of [-1,1]){l.push(knochen([[q*6.4,5.6,0],[q*7.8,2.4,2.4],[q*8.7,.6,9],[q*8.5,.3,16],[q*7,.2,22.5]],[1.5,1.5,1.35,1.3,1.1],KN[1],8,18),K(q*6.3,5.8,0,1.9,KN[2],1,1,1,9));for(let i=0;i<7;i++)l.push(zahn(q*(8.6-Math.pow(i/6,2.4)*1.3),1.5,6+i*2.5,1.5+(i%2)*.7,.55,false));}alle('SA_Kiefer',l);}
const O=new URL('../../assets/saurier.glb',import.meta.url).pathname;await new NodeIO().write(O,doc);console.log(fs.statSync(O).size);
