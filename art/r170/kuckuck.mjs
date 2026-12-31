// R170 Riesenkuckuck samt Uhrenhaus -> assets/kuckuck.glb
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
const H1=0x8a4a26,H2=0xa86234,H3=0x5e2f18,GD=0xffc94a,RT=0xd2382f,GN=0x3f8a45,GH=0x63ad55,CR=0xfff1d6,SW=0x1c1330,YE=0xffd23f,YD=0xf5b52a,BL=0x3a8fe0,BD=0x2668b8,OR=0xff8a2a,ZI=0xe08a5a;
const KU=(x,y,z,r,c,sx=1,sy=1,sz=1,n=18)=>F(new THREE.SphereGeometry(r,n,Math.ceil(n*.7)).scale(sx,sy,sz).translate(x,y,z),c);
const EX=(sh,t,c,z=0,b=.25)=>F(new THREE.ExtrudeGeometry(sh,{depth:t,bevelEnabled:b>0,bevelSize:b,bevelThickness:b,bevelSegments:2,curveSegments:14}).translate(0,0,z-t/2),c);
const form=(p,l)=>{const s=new THREE.Shape(p.map(q=>new THREE.Vector2(...q)));for(const h of l||[])s.holes.push(new THREE.Path(h.map(q=>new THREE.Vector2(...q))));return s;};
const kreis=(x,y,r,n=28)=>Array.from({length:n},(_,i)=>[x+Math.cos(i/n*Math.PI*2)*r,y+Math.sin(i/n*Math.PI*2)*r]);
const tor=(w,h)=>{const p=[[-w,-1],[-w,h-w*.45]];for(let i=1;i<14;i++){const a=Math.PI-i/14*Math.PI;p.push([Math.cos(a)*w,h-w*.45+Math.sin(a)*w*.45]);}p.push([w,h-w*.45],[w,-1]);return p;};
// Haus: Tor unten (17 breit, 10.5 hoch), Kuckuckstuer 12.8..22.6, Zifferblatt darueber. Vorderseite z=-5
{const l=[],T=tor(8.6,10.6),U=[[-19,-1],[-19,30],[0,46],[19,30],[19,-1]],tuer=[[-5,13],[-5,22.4],[5,22.4],[5,13]];
 // Umriss mit ausgespartem Tor: linker und rechter Teil
 const wand=(z,t,c,d=0)=>{const s=form([[-19-d,-1],[-19-d,30],[0,46+d],[19+d,30],[19+d,-1],...[...T].reverse()],[tuer]);l.push(EX(s,t,c,z));};
 wand(0,9,H1);
 // Bretterfugen und Balken
 for(let y=3;y<30;y+=3)for(const q of [-1,1])l.push(F(new THREE.BoxGeometry(9.6,.28,.4).translate(q*14,y,-4.9),H3));
 for(const q of [-1,1]){l.push(F(new THREE.BoxGeometry(1.5,31,1.6).translate(q*18.6,14.5,-4.6),H3),F(new THREE.BoxGeometry(1.3,10,1.4).translate(q*9.6,4,-4.9),H2));
  // Dach: Schindeln in Reihen
  for(let i=0;i<9;i++){const u=i/9,x=q*(1.6+u*22),y=47.6-u*19.2;for(let k=0;k<4;k++)l.push(F(new THREE.BoxGeometry(3.5,.75,4.1).rotateZ(-q*.72).translate(x+q*(k%2)*.3,y+.2*(k%2),-6.6+k*4.2),(i+k)%2?ZI:0xc8703f));}
  l.push(F(new THREE.BoxGeometry(33,1.5,1.3).rotateZ(-q*.7).translate(q*12.2,37.2,-8.9),GD));
  // Fenster mit Laeden und Blumenkasten
  const fx=q*14;l.push(F(new THREE.BoxGeometry(4,5,.5).translate(fx,17,-5),H3),F(new THREE.BoxGeometry(3.3,4.3,.6).translate(fx,17,-5.05),0xffe89a),F(new THREE.BoxGeometry(.35,4.4,.8).translate(fx,17,-5.1),CR),F(new THREE.BoxGeometry(3.4,.35,.8).translate(fx,17,-5.1),CR));for(const e of [-1,1])l.push(F(new THREE.BoxGeometry(1.5,4.8,.4).translate(fx+e*2.8,17,-5.2),GN));l.push(F(new THREE.BoxGeometry(5.4,1.1,1.5).translate(fx,13.8,-5.8),H2));for(let i=0;i<7;i++)l.push(KU(fx-2.3+i*.77,14.8+(i%2)*.3,-5.9,.62,i%2?RT:0xff7fb0,1,.9,1,9));for(let i=0;i<5;i++)l.push(KU(fx-2+i,14.1,-6.5,.5,GH,1.2,.8,.7,8));}
 // Rahmen: Tor, Kuckuckstuer
 {const P=T.slice(1,-1);l.push(knochen(P.map(p=>[p[0]*1.04,p[1]*1.03,-5.3]),[.85,.85],GD,9,40));}
 l.push(EX(form([[-6.2,11.8],[-6.2,22.6],[0,26.2],[6.2,22.6],[6.2,11.8]],[tuer]),1.2,H2,-5.4),F(new THREE.BoxGeometry(13.6,1,3.2).translate(0,12,-6.4),GD));for(const q of [-1,1])l.push(F(new THREE.BoxGeometry(8,.9,2.6).rotateZ(-q*.53).translate(q*3.3,24.8,-6.2),RT));
 l.push(F(new THREE.BoxGeometry(12,11,.5).translate(0,17.8,3.6),SW));
 // Zifferblatt
 const y=33;l.push(F(new THREE.CylinderGeometry(6.9,6.9,1.2,44).rotateX(Math.PI/2).translate(0,y,-5.2),H3),F(new THREE.TorusGeometry(6.6,.55,8,44).translate(0,y,-5.9),GD),F(new THREE.CylinderGeometry(6.2,6.2,.5,44).rotateX(Math.PI/2).translate(0,y,-5.8),CR));
 for(let i=0;i<12;i++){const a=i/12*Math.PI*2;l.push(F(new THREE.BoxGeometry(i%3?.5:.8,i%3?1.2:1.8,.3).translate(0,4.9,0).rotateZ(a).translate(0,y,-6.2),i%3?H3:RT));}
 // Laubschnitzerei am Giebel und Brezn obenauf
 for(let i=0;i<13;i++){const u=(i-6)/6,x=u*17,yy=45.4-Math.abs(u)*14.4;l.push(F(new THREE.SphereGeometry(1.7,8,6).scale(.6,1.25,.32).rotateZ(u*1.9).translate(x,yy-1.6,-9.8),i%2?GN:GH));}
 {const pr=[];for(let i=0;i<=40;i++){const t=i/40*Math.PI*2;pr.push([Math.sin(t)*3.1+Math.sin(2*t)*1.15,50.4+Math.cos(t)*2.2-Math.abs(Math.sin(t/2))*.4,-7]);}l.push(knochen([[-3.1,48.2,-7],[-1.6,49.6,-7],[1.3,51.6,-7],[3.6,52.7,-7],[4.3,50.8,-7],[2.6,48.8,-7],[0,48,-7],[-2.6,48.8,-7],[-4.3,50.8,-7],[-3.6,52.7,-7],[-1.3,51.6,-7],[1.6,49.6,-7],[3.1,48.2,-7]],[.55,.8,.8,.85,.95,1,1,1,.95,.85,.8,.8,.55],0xc8741f,10,60));}
 alle('KK_Haus',l);}
// Tuerfluegel: Angel bei x=0, reicht nach +x
{const l=[F(new THREE.BoxGeometry(4.9,9.2,.7).translate(2.45,0,0),RT),F(new THREE.BoxGeometry(3.7,3.6,.5).translate(2.45,2.2,-.25),0xe8574a),F(new THREE.BoxGeometry(3.7,3.6,.5).translate(2.45,-2.2,-.25),0xe8574a),KU(4.2,0,-.6,.45,GD)];for(const y of [2.2,-2.2])l.push(KU(2.05,y+.35,-.55,.6,CR,1,1,.4,10),KU(2.85,y+.35,-.55,.6,CR,1,1,.4,10),F(new THREE.ConeGeometry(.98,1.3,10).rotateX(Math.PI).scale(1,1,.3).translate(2.45,y-.55,-.55),CR));alle('KK_Tuer',l);}
// Tannenzapfen-Gewicht mit Kette
{const l=[F(new THREE.CylinderGeometry(.2,.2,16,6).translate(0,10.2,0),GD)];for(let r=0;r<8;r++){const y=-r*.78+2.2,w=1.65*Math.sin((r+1.2)/9.4*Math.PI);for(let k=0;k<9;k++){const a=(k+(r%2)*.5)/9*Math.PI*2;l.push(F(new THREE.SphereGeometry(.68,7,5).scale(.85,.5,1).rotateX(.6).translate(0,0,w).rotateY(a).translate(0,y,0),r%2?H1:H2));}}l.push(KU(0,-.4,0,1.45,H3,1,2,1,12));alle('KK_Zapfen',l);}
// Kuckuck: Ursprung in der Brust, schaut nach -z
{const l=[KU(0,0,0,4.7,YE,1,.95,1.12,32),KU(0,-1.2,-1.5,3.9,0xfff0b0,.95,.85,.95,24),KU(0,4.6,-4.4,3.5,YE,1,1,1,28),
 F(new THREE.ConeGeometry(1.35,4.4,14).rotateX(-Math.PI/2).scale(1,.8,1).translate(0,4.4,-9.4),OR),F(new THREE.ConeGeometry(1.05,3.2,14).rotateX(-Math.PI/2).scale(1,.6,1).rotateX(.22).translate(0,3.4,-8.4),0xe06a1a),KU(0,3.75,-7.6,.9,0xb02a3a,1,.6,.9,12)];
 for(const q of [-1,1]){l.push(KU(q*1.65,5.7,-6.7,1.25,0xffffff,.8,1.15,.6,20),KU(q*1.7,5.6,-7.32,.68,BD,.8,1.15,.4,14),KU(q*1.7,5.55,-7.55,.4,0x140d14,.8,1.15,.35,12),KU(q*1.95,5.95,-7.68,.16,0xffffff,1,1,.5,8),KU(q*2.5,4.1,-6.3,.8,0xff8a7a,1,.7,.5,12),
  // Fluegel, angelegt
  knochen([[q*4.1,1.6,-1.6],[q*5.4,.2,.8],[q*5.1,-1.2,3.6],[q*3.8,-1.8,6.4]],[2.1,2.5,1.8,.4],BL,14,16,.8),knochen([[q*4.9,.6,.6],[q*5.7,-1,3.2],[q*5,-2.2,5.6]],[1.2,1.3,.25],BD,10,12,.8),
  // Fuesse
  knochen([[q*1.8,-3.8,-.6],[q*1.9,-5,-1.2]],[.4,.4],OR,7,4));for(let k=-1;k<2;k++)l.push(knochen([[q*1.9,-5,-1.2],[q*1.9+k*.7,-5.4,-2.6]],[.36,.2],OR,6,4));}
 for(let k=-2;k<=2;k++)l.push(knochen([[k*.6,.6,4.4],[k*1.2,2,7.4],[k*1.9,4,10]],[1,1.1,.3],k%2?BL:BD,9,12,.7));
 // Trachtenhut
 for(const g of [F(new THREE.CylinderGeometry(3.3,3.5,.45,28),GN),F(new THREE.CylinderGeometry(1.6,2.4,2.3,26).translate(0,1.25,0),0x39925a),F(new THREE.CylinderGeometry(2.36,2.46,.6,26).translate(0,.5,0),GD),knochen([[1.9,.8,.2],[2.8,3.2,0],[2.4,5.4,-.4]],[.25,.75,.08],RT,9,12)]){g.rotateZ(-.12).rotateX(.08).translate(0,7.5,-3.9);l.push(g);}
 alle('KK_Vogel',l);}
alle('KK_Stab',[F(new THREE.BoxGeometry(1,1,1),GD)]);
const O=process.env.ZIEL||new URL('../../assets/kuckuck.glb',import.meta.url).pathname;await new NodeIO().write(O,doc);console.log(fs.statSync(O).size);
