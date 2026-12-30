// R144 Neue Fahrer: Barbar (Nachtfron), Dabbes (Vollgas Hinnerpalz), Elwedritsch; dazu das Schorle-Gefaehrt. Blick +z, Sitz y=-.55, Kopf um y=1.25
import fs from 'fs';import * as T from 'three';import {mergeGeometries,mergeVertices} from 'three/examples/jsm/utils/BufferGeometryUtils.js';import {MeshoptSimplifier as MS} from 'meshoptimizer';import {Document,NodeIO} from '@gltf-transform/core';
const io=new NodeIO(),OUT='/home/claude/zipflhosn-karts/assets/';let L;await MS.ready;
const V=(x,y,z)=>new T.Vector3(x,y,z),add=(g,c,pid=0,mat='Stoff')=>{g=g.index?g.toNonIndexed():g;g.computeVertexNormals&&0;L.push({g,c:new T.Color(c),pid,mat});return g;};
const K=(x,y,z,r,c,sx=1,sy=1,sz=1,pid=0,mat,n=18)=>add(new T.SphereGeometry(r,n,Math.ceil(n*.66)).scale(sx,sy,sz).translate(x,y,z),c,pid,mat);
// verjuengte Kapsel von a nach b
function kap(a,b,r0,r1,c,pid=0,mat,n=14){const d=V(...b).sub(V(...a)),l=d.length(),p=[];for(let i=0;i<=6;i++){const w=-Math.PI/2+i/6*Math.PI/2;p.push(new T.Vector2(Math.cos(w)*r0,Math.sin(w)*r0));}for(let i=0;i<=6;i++){const w=i/6*Math.PI/2;p.push(new T.Vector2(Math.cos(w)*r1,l+Math.sin(w)*r1));}
 const g=new T.LatheGeometry(p,n);g.applyQuaternion(new T.Quaternion().setFromUnitVectors(V(0,1,0),d.normalize())).translate(...a);return add(g,c,pid,mat);}
const roehre=(P,r,c,pid=0,mat,n=8)=>{const k=new T.CatmullRomCurve3(P.map(p=>V(...p)));return add(new T.TubeGeometry(k,P.length*4,r,n,false),c,pid,mat);};
// Haarstraehne / Feder: spitz zulaufend entlang einer Kurve
function locke(P,r,c,pid=0,flach=.55,mat){const k=new T.CatmullRomCurve3(P.map(p=>V(...p))),n=8,m=7,pos=[],ix=[];const F=k.computeFrenetFrames(n,false);for(let i=0;i<=n;i++){const u=i/n,q=k.getPointAt(u),w=r*Math.min(1,.55+u*2)*Math.pow(1-u,.62)+.004;for(let j=0;j<m;j++){const a=j/m*6.2832;pos.push(...q.clone().addScaledVector(F.normals[i],Math.cos(a)*w).addScaledVector(F.binormals[i],Math.sin(a)*w*flach).toArray());}}
 for(let i=0;i<n;i++)for(let j=0;j<m;j++){const a=i*m+j,b=i*m+(j+1)%m;ix.push(a,b,a+m,b,b+m,a+m);}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(pos,3));g.setIndex(ix);g.computeVertexNormals();return add(g,c,pid,mat);}
const lathe=(p,c,x,y,z,pid=0,mat,rot=[0,0,0],s=[1,1,1],n=24)=>add(new T.LatheGeometry(p.map(a=>new T.Vector2(...a)),n).scale(...s).rotateX(rot[0]).rotateZ(rot[2]).rotateY(rot[1]).translate(x,y,z),c,pid,mat);
function weich(x,y,z,w,h,d,e,c,pid=0,mat,n=24){const g=new T.SphereGeometry(1,n,Math.ceil(n*.7)),p=g.attributes.position,f=(v,r)=>Math.sign(v)*Math.pow(Math.abs(v),e)*r/2;for(let i=0;i<p.count;i++)p.setXYZ(i,f(p.getX(i),w),f(p.getY(i),h),f(p.getZ(i),d));g.computeVertexNormals();return add(g.translate(x,y,z),c,pid,mat);}
const ring=(x,y,z,R,r,c,pid=0,mat,rx=Math.PI/2,s=[1,1,1])=>add(new T.TorusGeometry(R,r,8,28).rotateX(rx).scale(...s).translate(x,y,z),c,pid,mat);
const glocke=(x,y,z,s,pid=0,rz=0)=>{lathe([[0,.5],[.12,.49],[.24,.42],[.29,.3],[.32,.05],[.38,-.12],[.5,-.26],[.5,-.31],[.42,-.29],[.2,-.2],[0,-.18]].map(a=>[a[0]*s,a[1]*s]),0xd9a441,x,y,z,pid,'Messing',[0,0,rz]);};
const auge=(x,y,z,iris,s=1,dx=0)=>{const p=x<0?5:6;K(x,y,z,.125*s,0xffffff,1,1.18,.62,p);K(x+dx-Math.sign(x)*.012,y-.005,z+.055*s,.08*s,iris,1,1.12,.6,p);K(x+dx-Math.sign(x)*.012,y-.005,z+.082*s,.046*s,0x14100e,1,1.1,.6,p);K(x+dx+.022,y+.04,z+.108*s,.02*s,0xffffff,1,1,.6,p,undefined,8);};
const glied=(P,R,c,pid)=>{for(let i=0;i<P.length-1;i++)kap(P[i],P[i+1],R[i],R[i+1],c,pid);};
async function raus(datei,name,ziel=12000){for(const [dt,z] of [[datei,ziel],['lo/'+datei,ziel*.45]])await raus1(dt,name,z);}
async function raus1(datei,name,ziel){const ges=L.reduce((a,q)=>a+q.g.attributes.position.count/3,0);const doc=new Document(),buf=doc.createBuffer(),nd=doc.createNode(name),m=doc.createMesh(name).setExtras({});doc.createScene().addChild(nd.setMesh(m));
 const RM={Stoff:[.72,0],CapPaint:[.5,0],BodyPaint:[.35,.05],Messing:[.32,.55],Glas:[.08,0],Stahl:[.35,.6],KartLight:[.3,0],TailLight:[.4,0]};let n=0;
 for(const mt of [...new Set(L.map(q=>q.mat||'Stoff'))]){const G=L.filter(q=>(q.mat||'Stoff')===mt).map(q=>{const g=q.g,N=g.attributes.normal,k=g.attributes.position.count,c=new Float32Array(k*3),p=new Float32Array(k).fill(q.pid),w=mt==='CapPaint'||mt==='BodyPaint';for(let i=0;i<k;i++){const h=.8+.2*(N.getY(i)*.5+.5);c[i*3]=(w?1:q.c.r)*h;c[i*3+1]=(w?1:q.c.g)*h;c[i*3+2]=(w?1:q.c.b)*h;}const o=new T.BufferGeometry();o.setAttribute('position',g.attributes.position);o.setAttribute('normal',N);o.setAttribute('color',new T.BufferAttribute(c,3));o.setAttribute('pid',new T.BufferAttribute(p,1));return o;});
  const g=mergeVertices(mergeGeometries(G),1e-4),A=(t,a)=>doc.createAccessor().setType(t).setArray(a).setBuffer(buf);let I=new Uint32Array(g.index.array);{const N=g.attributes.position.count,at=new Float32Array(N*7);for(let i=0;i<N;i++){at.set([g.attributes.normal.getX(i),g.attributes.normal.getY(i),g.attributes.normal.getZ(i),g.attributes.color.getX(i),g.attributes.color.getY(i),g.attributes.color.getZ(i),g.attributes.pid.getX(i)],i*7);}
   const [q]=MS.simplifyWithAttributes(I,new Float32Array(g.attributes.position.array),3,at,7,[.35,.35,.35,.4,.4,.4,1],null,Math.floor(I.length/3*Math.min(1,ziel/ges))*3,.03,[]);I=q;const ab=new Map(),J=[...I].map(v=>{let k=ab.get(v);if(k===undefined)ab.set(v,k=ab.size);return k;}),src=[...ab.keys()];for(const k of ['position','normal','color','pid']){const a=g.attributes[k],m=a.itemSize;g.setAttribute(k,new T.BufferAttribute(new Float32Array(src.flatMap(v=>[...a.array.slice(v*m,v*m+m)])),m));}I=new Uint32Array(J);}n+=I.length/3;const M=doc.createMaterial(mt).setRoughnessFactor(RM[mt][0]).setMetallicFactor(RM[mt][1]).setDoubleSided(true);if(mt==='Glas')M.setAlphaMode('BLEND').setBaseColorFactor([1,1,1,.42]);if(mt==='KartLight')M.setEmissiveFactor([1,.85,.5]);if(mt==='TailLight')M.setEmissiveFactor([.9,.1,.08]);
  m.addPrimitive(doc.createPrimitive().setMaterial(M).setIndices(A('SCALAR',g.attributes.position.count<65536?new Uint16Array(I):new Uint32Array(I))).setAttribute('POSITION',A('VEC3',new Float32Array(g.attributes.position.array))).setAttribute('NORMAL',A('VEC3',new Float32Array(g.attributes.normal.array))).setAttribute('COLOR_0',A('VEC3',new Float32Array(g.attributes.color.array))).setAttribute('_PID',A('SCALAR',new Float32Array(g.attributes.pid.array))));}
 await io.write(OUT+datei+'.glb',doc);console.log(datei,n,'Dreiecke',fs.statSync(OUT+datei+'.glb').size);}
const R=(s=>()=>(s=(s*16807)%2147483647)/2147483647)(7);
// ---------------------------------------------------------------- Barbar
{L=[];const H=0xc98a62,HD=0xb5754f,HA=0x3a261b,HA2=0x5a3a26,LE=0x5a3822,FE=0x6e5136,ST=0xa9b2bd;
 K(0,.42,-.02,.4,H,1.08,1,.82);K(0,.02,0,.34,H,1.05,1.1,.86);for(const s of [-1,1]){K(s*.17,.5,.24,.2,H,1.05,.8,.6);K(s*.075,.16,.27,.085,HD,1,.75,.5);K(s*.075,.02,.275,.08,HD,1,.75,.5);K(s*.33,.6,-.02,.17,H,1,1,1);}
 kap([0,.6,-.02],[0,.95,0],.2,.18,H);
 // Lederriemen ueber Kreuz mit Nieten und Gloeckchen
 for(const s of [-1,1]){roehre([[s*.34,.66,.12],[s*.2,.5,.36],[0,.3,.4],[-s*.2,.08,.33],[-s*.32,-.1,.18]],.042,LE);for(const [x,y,z] of [[s*.26,.57,.31],[s*.1,.41,.42],[-s*.12,.18,.4]])K(x,y,z,.03,0xe0b050,1,1,1,0,'Messing',8);}
 glocke(0,.27,.45,.17);
 ring(0,-.2,0,.35,.075,LE,0,undefined,Math.PI/2,[1.06,1,.92]);glocke(0,-.2,.36,.24);for(let k=0;k<9;k++){const a=k/9*6.283;K(Math.sin(a)*.38,-.13,Math.cos(a)*.33,.03,0xe0b050,1,1,1,0,'Messing',8);}
 // Schurz in Kartfarbe, Fellrock
 weich(0,-.4,.3,.34,.42,.1,.7,0xffffff,0,'CapPaint');for(let k=0;k<20;k++){const a=.5+k/19*5.28,x=Math.sin(a),z=Math.cos(a);locke([[x*.34,-.22,z*.3],[x*.42,-.38,z*.38],[x*.43,-.58,z*.4]],.085,k%3?FE:HA2,0,.5);}
 // Beine mit Fellstiefeln
 for(const s of [-1,1]){glied([[s*.18,-.32,.08],[s*.25,-.16,.5],[s*.25,-.42,.78]],[.17,.13,.12],H,0);kap([s*.25,-.28,.66],[s*.25,-.46,.84],.15,.13,LE);K(s*.25,-.5,.92,.15,LE,.9,.62,1.35);for(let k=0;k<8;k++){const a=k/8*6.283;locke([[s*.25+Math.sin(a)*.13,-.24+Math.cos(a)*.06,.62],[s*.25+Math.sin(a)*.2,-.32+Math.cos(a)*.1,.7]],.06,FE,0,.5);}}
 // Arme: rechts Eisenschiene, links rote Binden
 for(const s of [-1,1]){const p=s<0?7:8;glied([[s*.38,.64,0],[s*.52,.44,.26],[s*.33,.4,.62]],[.165,.135,.09],H,p);K(s*.46,.56,.12,.16,H,.9,1,1.15,p);K(s*.31,.41,.68,.115,HD,1,.95,1,p);for(let k=0;k<4;k++)K(s*.31+(k-1.5)*.05,.47,.75,.042,H,1,1,1.2,p,undefined,8);
  if(s<0)kap([s*.5,.44,.32],[s*.38,.41,.53],.145,.115,ST,p,'Stahl');else for(let k=0;k<3;k++){const u=.2+k*.27;ring(s*(.52-.19*u),.44-.04*u,.26+.36*u,.125-.02*u,.034,0xb8322a,p,undefined,.2);}}
 // Schulterpanzer: gesprungene Glocke links, Fell rechts
 glocke(.55,.74,.0,.62,0,-.5);roehre([[.55,.86,.2],[.6,.74,.24],[.58,.66,.27],[.64,.58,.28]],.014,0x2a1c10);ring(.4,.98,-.02,.05,.018,0xd9a441,0,'Messing',0);
 for(let k=0;k<22;k++){const a=R()*6.283,x=-.4+Math.cos(a)*.14,z=Math.sin(a)*.2;locke([[x,.8,z],[x-.12-R()*.05,.76,z*1.3],[x-.2-R()*.06,.62-R()*.08,z*1.5]],.07,k%3?FE:HA2,0,.5);}
 for(let k=0;k<16;k++){const a=k/16*6.283;locke([[Math.sin(a)*.2,.84,Math.cos(a)*.18-.02],[Math.sin(a)*.34,.8,Math.cos(a)*.3-.02],[Math.sin(a)*.42,.68,Math.cos(a)*.36]],.07,k%2?FE:HA2,0,.5);}
 // Kopf
 K(0,1.27,0,.46,H,.98,1.06,.95,1);K(0,1.02,.1,.3,H,1.1,.72,1,1);for(const s of [-1,1]){K(s*.45,1.24,0,.1,HD,.5,1,.8,1);auge(s*.17,1.31,.37,0x4a7aa8,1);kap([s*.07,1.475,.44],[s*.29,1.5,.36],.05,.035,HA,s<0?2:3);K(s*.25,1.14,.36,.07,0xd98a68,1,.7,.5,1,undefined,10);}
 K(0,1.19,.47,.085,HD,.9,1,1,1);K(0,1.27,.44,.055,H,.8,1.6,.8,1);
 for(const [y,w] of [[1.24,.03],[1.14,.024]])roehre([[.12,y,.445],[.24,y-.02,.415],[.36,y-.05,.31]],w,0x2f78b8,1);roehre([[.17,1.52,.42],[.2,1.62,.36]],.03,0x2f78b8,1);
 K(0,1.03,.4,.1,0x6a2a22,1.25,.4,.5,4);
 for(const s of [-1,1])locke([[s*.01,1.115,.46],[s*.13,1.1,.45],[s*.26,1.03,.36]],.055,HA,1,.7);
 for(let k=0;k<17;k++){const a=-1.45+k/16*2.9,x=Math.sin(a),z=Math.cos(a),l=.18+.24*Math.cos(a)**2;locke([[x*.36,1.06-.05*Math.cos(a),z*.32+.06],[x*.36,.95-.04*Math.cos(a),z*.4+.09],[x*.27,.92-l,z*.4+.12]],.085,k%4===1?HA2:HA,1,.75);}
 for(let k=0;k<34;k++){const a=.72+k/33*4.84,x=Math.sin(a),z=Math.cos(a),y0=1.68-R()*.06,q=R()*.08;locke([[x*.16,y0+.05,z*.16-.02],[x*.44,1.55,z*.42-.03],[x*(.53+q),1.2,z*(.5+q)-.03],[x*(.5+q),.86-R()*.16,z*(.5+q)-.05]],.105,k%5===2?HA2:HA,1,.6);}
 K(0,1.5,-.06,.42,HA,1.06,.72,1.0,1);for(let k=0;k<7;k++){const u=k/6*2-1;locke([[u*.06,1.79,-.05],[u*.24,1.74,.24],[u*.38,1.55,.33]],.075,k%3===1?HA2:HA,1,.6);}
 ring(0,1.53,-.01,.445,.045,0xffffff,1,'CapPaint',Math.PI/2+.09,[1,1,1]);glocke(0,1.55,.46,.13,1);for(const s of [-1,1]){roehre([[s*.4,1.25,.22],[s*.44,1.0,.24],[s*.42,.8,.26]],.035,HA2,1);K(s*.42,.78,.26,.045,0xe0b050,1,1,1,1,'Messing',10);}
 await raus('driver_barbar','Barbar',15000);}
// ---------------------------------------------------------------- Dabbes, der Aushilfs-Roboter aus Vollgas Hinnerpalz
{L=[];const PE=0x2a8a92,OR=0xf0792c,CR=0xf6eeda,DU=0x23292d,GE=0xf7c600,GR=0x68737b,RO=0xd8322a;
 lathe([[0,-.5],[.22,-.49],[.36,-.36],[.43,-.1],[.43,.2],[.36,.46],[.24,.62],[.12,.68],[0,.68]],PE,0,0,0,0,undefined,[0,0,0],[1,1,.88],30);
 weich(0,.22,.34,.42,.34,.16,.45,CR);for(let i=0;i<3;i++)K(-.1+i*.1,.31,.425,.03,[0xe0453a,GE,0x4fae5a][i],1,1,.7,0,undefined,10);weich(0,.17,.425,.26,.07,.03,.4,DU);ring(0,-.16,0,.425,.05,0x7a4a2a,0,undefined,Math.PI/2,[1,1,.9]);weich(0,-.16,.4,.16,.12,.05,.4,GE,0,'Messing');
 for(const y of [.4,-.32])ring(0,y,0,y>0?.4:.385,.009,0x174f55,0,undefined,Math.PI/2,[1,1,.88]);weich(0,.12,-.38,.46,.5,.22,.5,OR);
 for(let i=0;i<3;i++)ring(0,.68+i*.05,0,.12,.026,GR);
 // Halstuch in Rot mit Punkten
 ring(0,.68,.01,.24,.085,RO,0,undefined,Math.PI/2+.1,[1.12,1,1]);for(let i=0;i<10;i++){const a=i/10*6.283;K(Math.sin(a)*.34,.69-Math.cos(a)*.03,Math.cos(a)*.31+.01,.022,0xfff3dc,1,1,1,0,undefined,8);}locke([[.18,.66,.28],[.26,.5,.38],[.24,.32,.44]],.1,RO,0,.35);locke([[.18,.66,.28],[.12,.5,.42],[.06,.38,.46]],.08,RO,0,.35);
 // Beine
 for(const s of [-1,1]){K(s*.19,-.4,.06,.14,OR);kap([s*.19,-.38,.1],[s*.25,-.18,.48],.085,.075,GR);K(s*.25,-.17,.5,.125,OR);K(s*.25,-.14,.56,.1,CR,1,1,.7);kap([s*.25,-.2,.52],[s*.25,-.44,.8],.09,.14,CR);weich(s*.25,-.47,.93,.3,.22,.46,.6,PE);weich(s*.25,-.55,.93,.31,.08,.47,.5,DU);}
 // Arme: Kugelgelenke, Greifhaende
 for(const s of [-1,1]){const p=s<0?7:8;K(s*.43,.48,0,.135,OR,1,1,1,p);kap([s*.45,.46,.03],[s*.55,.36,.28],.075,.07,GR,p);K(s*.55,.35,.3,.1,OR,1,1,1,p);kap([s*.54,.35,.34],[s*.36,.38,.58],.085,.125,CR,p);K(s*.32,.4,.66,.1,DU,1,1,1,p);for(const [x,y] of [[-.05,.09],[.05,.09],[0,-.08]])kap([s*.32+x,.4+y,.68],[s*.32+x*.6,.4+y*1.25,.79],.034,.028,OR,p);}
 // Kopf: cremefarbener Kasten mit dunklem Schirm, Bernsteinaugen
 weich(0,1.26,0,1.02,.8,.8,.5,CR,1,undefined,34);weich(0,1.24,.29,.82,.54,.3,.42,DU,1,undefined,30);for(const s of [-1,1]){const p=s<0?5:6;weich(s*.19,1.29,.43,.17,.27,.08,.8,0xffc24a,p,'KartLight',16);K(s*.19+.03,1.35,.475,.028,0xffffff,1,1,.5,p,undefined,8);kap([s*.1,1.475,.415],[s*.28,1.485,.39],.03,.024,0x6a3f1c,s<0?2:3);K(s*.33,1.13,.42,.05,0xff6f7f,1,.6,.4,1,undefined,10);
  add(new T.CylinderGeometry(.17,.19,.14,22).rotateZ(Math.PI/2).translate(s*.54,1.25,0),OR,1);add(new T.CylinderGeometry(.08,.08,.18,16).rotateZ(Math.PI/2).translate(s*.55,1.25,0),DU,1);}
 {const k=new T.TorusGeometry(.105,.022,8,18,Math.PI).rotateZ(Math.PI).translate(0,1.13,.435);add(k,0xffc24a,4,'KartLight');}for(let i=0;i<4;i++)weich(-.06+i*.04,1.015,.4,.018,.05,.03,.5,GR,1,undefined,8);
 // Kappe in Kartfarbe, Antenne
 {const k=new T.SphereGeometry(.5,28,12,0,6.2832,0,1.45).scale(1.04,.72,.86).translate(0,1.53,-.03);add(k,0xffffff,1,'CapPaint');const s=new T.CylinderGeometry(.46,.49,.045,24,1,false,-1.15,2.3).translate(0,1.59,.26);add(s,0xffffff,1,'CapPaint');K(0,1.89,-.03,.045,0xffffff,1,.6,1,1,'CapPaint',10);}
 kap([.3,1.76,-.16],[.38,2.12,-.2],.022,.016,DU,1,undefined,8);K(.385,2.16,-.2,.06,0xff5a3a,1,1,1,1,'TailLight',12);
 await raus('driver_dabbes','Dabbes');}
// ---------------------------------------------------------------- Elwedritsch: Huhn mit Geweih, langem Schnabel und bunten Schuppenfedern
{L=[];const B=0xb8662c,B2=0x8f4a1e,HE=0xf0c98a,GR=0x2f8f6c,TU=0x2aa0a8,GO=0xe0a030,RO=0xc04a2a,HO=0xe8d6ac;
 K(0,.1,0,.46,B,1,1.12,.95);K(0,.08,.18,.36,HE,.9,1.15,.85);kap([0,.45,.02],[0,1.05,.02],.27,.25,B);
 for(let r=0;r<4;r++)for(let k=0;k<9-r;k++){const a=(k-(8-r)/2)*.27,y=.42-r*.17;locke([[Math.sin(a)*.4,y+.08,Math.cos(a)*.38+.06],[Math.sin(a)*.47,y,Math.cos(a)*.47+.06],[Math.sin(a)*.45,y-.12,Math.cos(a)*.47+.06]],.07,r%2?HE:0xf8e2b8,0,.4);}
 // Rueckenkamm und Schwanz
 for(let k=-3;k<=3;k++){const s=k*.16;locke([[s*.6,.05,-.34],[s*1.5,.36,-.62],[s*2.4,.74-Math.abs(k)*.07,-.7]],.13,[GO,TU,GR,RO][Math.abs(k)],0,.35);locke([[s*.5,-.05,-.36],[s*1.6,.1,-.72],[s*2.7,.3-Math.abs(k)*.05,-.95]],.12,[RO,GO,TU,GR][Math.abs(k)],0,.35);}
 for(const s of [-1,1]){K(s*.2,-.32,.12,.17,B2);kap([s*.2,-.34,.18],[s*.24,-.2,.5],.075,.06,0xf0a030);kap([s*.24,-.2,.5],[s*.24,-.46,.74],.055,.055,0xf0a030);for(const q of [-1,0,1])kap([s*.24,-.48,.76],[s*.24+q*.13,-.52,.98-Math.abs(q)*.03],.05,.035,0xf0a030);
  // Fluegel halten das Lenkrad
  const p=s<0?7:8;K(s*.42,.4,.04,.17,B2,.7,1,1,p);glied([[s*.42,.42,.05],[s*.54,.36,.3],[s*.33,.4,.6]],[.15,.13,.08],B,p);for(let k=0;k<6;k++){const u=k/5;locke([[s*(.5-.12*u*u),.38,.12+.46*u],[s*(.62-.18*u*u),.24,.12+.5*u],[s*(.64-.22*u*u),.06+.1*u,.08+.52*u]],.085,[B2,GR,TU,GO,B2,GR][k],p,.35);}for(let k=0;k<3;k++)locke([[s*.34,.42+k*.03-.03,.58],[s*.27,.44+k*.05-.04,.72],[s*.18,.45+k*.06-.05,.76]],.05,B2,p,.5);}
 // Schal in Kartfarbe
 ring(0,.8,.03,.28,.1,0xffffff,0,'CapPaint',Math.PI/2+.12,[1.02,1,1]);locke([[-.16,.78,.28],[-.24,.58,.42],[-.2,.36,.5]],.12,0xffffff,0,.35,'CapPaint');
 // Kopf
 K(0,1.27,0,.44,B,.98,1.02,1,1);K(0,1.16,.2,.28,HE,1.1,.8,.85,1);for(const s of [-1,1]){auge(s*.18,1.36,.34,0x5a8a2a,1.12,-s*.01);kap([s*.08,1.555,.41],[s*.3,1.56,.3],.042,.03,B2,s<0?2:3);K(s*.3,1.16,.32,.075,0xf08a6a,1,.7,.5,1,undefined,10);
  // Geweih
  roehre([[s*.2,1.6,-.02],[s*.3,1.82,-.04],[s*.5,2.0,-.02],[s*.54,2.22,0]],.048,HO,1);roehre([[s*.3,1.82,-.04],[s*.24,2.0,.03],[s*.27,2.13,.06]],.036,HO,1);roehre([[s*.46,1.97,-.02],[s*.64,2.0,.04],[s*.74,2.1,.06]],.034,HO,1);for(const [x,y,z] of [[.54,2.22,0],[.27,2.13,.06],[.74,2.1,.06]])K(s*x,y,z,.045,0xf8ecd0,1,1,1,1,undefined,8);
  for(let k=0;k<4;k++)locke([[s*.36,1.3-k*.07,-.02-k*.03],[s*.5,1.32-k*.09,-.12-k*.03],[s*.6,1.24-k*.12,-.24]],.07,[TU,GR,GO,B2][k],1,.4);}
 for(let k=-2;k<=2;k++)locke([[k*.05,1.66,.02],[k*.11,1.86-Math.abs(k)*.03,-.06],[k*.16,1.98-Math.abs(k)*.08,-.24]],.075,[RO,GO,GR][Math.abs(k)],1,.45);
 // Schnabel: oben fest, unten beweglich
 {const o=new T.ConeGeometry(.15,.62,18,6).scale(1,1,.72).rotateX(Math.PI/2).translate(0,0,.31);const p=o.attributes.position;for(let i=0;i<p.count;i++){const z=p.getZ(i);p.setY(i,p.getY(i)-Math.pow(Math.max(0,z)/.62,2)*.12);}o.computeVertexNormals();add(o.translate(0,1.23,.36),0xf5b83a,1);add(new T.ConeGeometry(.105,.4,14).scale(1,1,.5).rotateX(Math.PI/2+.12).translate(0,1.115,.54),0xd88f22,4);for(const s of [-1,1])K(s*.05,1.29,.5,.018,0x8a5a14,1,.7,1.4,1,undefined,8);}
 locke([[0,1.04,.42],[.02,.94,.46],[0,.84,.42]],.07,0xd03a2a,1,.6);
 await raus('driver_elwe','Elwe');}
// ---------------------------------------------------------------- Schorle-Gefaehrt: Dubbeglas als Bug, Weinkiste als Wanne, Flaschen als Auspuff
{L=[];const HZ=0xb98a52,HD=0x8a6238,WE=0xf2c02e,GL=0xdff2ee,GRN=0x2f6b3a;
 weich(0,.38,-.1,1.5,.2,3.5,.35,0x3a3f46);
 // Kiste
 for(const s of [-1,1])for(let k=0;k<3;k++)weich(s*.78,.55+k*.23,-.62,.1,.2,2.1,.25,k%2?HD:HZ);for(let k=0;k<3;k++)weich(0,.55+k*.23,-1.68,1.6,.2,.1,.25,k%2?HD:HZ);for(const s of [-1,1])for(const z of [-1.6,-.62,.36])weich(s*.84,.76,z,.07,.74,.12,.3,HD);
 weich(0,.92,-1.28,1.3,.85,.26,.45,0x9c2f3c);weich(0,.56,-.7,1.25,.16,1.2,.4,0x9c2f3c);
 // Kotfluegel und Seitenleisten in Kartfarbe
 for(const s of [-1,1]){for(const [z,r,y] of [[1,.62,.44],[-.9,.7,.5]]){const g=new T.TorusGeometry(r,.13,10,20,Math.PI*.92).rotateZ(Math.PI*.04).scale(1,1,2.1).rotateY(Math.PI/2).translate(s*1.03,y,z);add(g,0xffffff,0,'BodyPaint');}weich(s*.98,.4,.05,.3,.16,1.1,.4,0xffffff,0,'BodyPaint');}
 weich(0,.34,2.12,1.7,.2,.2,.45,0xffffff,0,'BodyPaint');
 // Dubbeglas: liegt mit der Oeffnung nach vorn, Schorle leuchtet durch
 const P=[[.02,0],[.5,0],[.56,.06],[.585,.3],[.63,.8],[.675,1.3],[.69,1.42],[.655,1.42],[.6,.8],[.54,.14],[0,.12]],rot=[Math.PI/2-.13,0,0],Y=.86,Z=.72;lathe(P,GL,0,Y,Z,0,'Glas',rot,[1,1,1],36);
 lathe([[0,.1],[.53,.1],[.59,.7],[.63,1.24],[0,1.24]],WE,0,Y,Z,0,'Stoff',rot,[1,1,1],32);
 const auf=(a,h,r)=>V(Math.sin(a)*r,h,Math.cos(a)*r).applyAxisAngle(V(1,0,0),rot[0]).add(V(0,Y,Z));
 for(let k=0;k<4;k++)for(let i=0;i<9;i++){const a=(i+(k%2)*.5)/9*6.2832,h=.28+k*.3,r=.585+.075*(h/1.3)+.012,q=auf(a,h,r),m=auf(a,h,r+1).sub(q).normalize(),g=new T.SphereGeometry(.115,12,8).scale(1,1,.28).applyQuaternion(new T.Quaternion().setFromUnitVectors(V(0,0,1),m)).translate(...q.toArray());add(g,0xf8e79a,0,'Stahl');}
 for(let i=0;i<13;i++){const a=R()*6.283,r=Math.sqrt(R())*.55,q=auf(a,1.27+R()*.05,r);K(q.x,q.y,q.z,.045+R()*.06,0xfffdf0,1,1,1,0,undefined,8);}
 {const q=auf(Math.PI-.5,1.4,.64),g=new T.CylinderGeometry(.3,.3,.07,22).rotateX(Math.PI/2).rotateY(.35).translate(q.x,q.y+.06,q.z);add(g,0xf6d23a);const h=new T.CylinderGeometry(.24,.24,.085,22).rotateX(Math.PI/2).rotateY(.35).translate(q.x,q.y+.06,q.z);add(h,0xfff3a8);}
 for(const s of [-1,1]){K(s*.74,.66,2.0,.15,0xfff2c0,1,1,.7,0,'KartLight',14);ring(s*.74,.66,1.98,.16,.035,0xd9a441,0,'Messing',0);}
 // Flaschen: Riesling und Sprudel
 for(const [s,c,k] of [[-1,GRN,0xd9a441],[1,0x8fc6e8,0x2a5fa8]]){lathe([[0,-.62],[.17,-.62],[.19,-.56],[.19,.1],[.15,.28],[.07,.42],[.065,.68],[.085,.7],[.085,.76],[0,.76]],c,s*.46,.44,-1.62,0,'Stahl',[-Math.PI/2,0,0]);add(new T.CylinderGeometry(.196,.196,.36,20,1,true).rotateX(Math.PI/2).translate(s*.46,.44,-1.4),0xfaf4e2);add(new T.CylinderGeometry(.1,.1,.12,14).rotateX(Math.PI/2).translate(s*.46,.44,-2.38),k,0,'Messing');}
 // Trauben auf der Kiste
 for(const s of [-1,1])for(let i=0;i<13;i++){const u=i<5?0:i<9?1:i<12?2:3,n=[5,4,3,1][u],a=i*2.4;K(s*.8+Math.cos(a)*.1*(1-u*.25),1.16-u*.12,-1.48+Math.sin(a)*.1*(1-u*.25),.075,s<0?0x6a2f7a:0xa8c84a,1,1,1,0,undefined,10);}for(const s of [-1,1])locke([[s*.8,1.24,-1.48],[s*.92,1.36,-1.4],[s*1.06,1.3,-1.28]],.13,0x3f8a3a,0,.3);
 for(const s of [-1,1])weich(s*.6,.98,-1.76,.24,.12,.06,.4,0xff2a1a,0,'TailLight',12);
 // Lenkrad
 ring(0,1.36,.34,.3,.045,0x2a2320,0,undefined,-.55);kap([0,1.34,.36],[0,1.1,.72],.05,.05,0x555b62);K(0,1.36,.34,.075,0xd9a441,1,1,.6,0,'Messing',10);
 await raus('gefaehrt','KB_Schorle',15000);}
