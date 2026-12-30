// R144: Bauteile aus Nachtfron / Nachtmahr (Glockenschmiede, Orgel, Raederwerk, Pendel, Wasserspeier, Glasturm) -> assets/nacht.glb
import fs from 'fs';import {execSync} from 'child_process';import {MeshoptSimplifier as MS} from 'meshoptimizer';import {Document,NodeIO} from '@gltf-transform/core';
await MS.ready;const io=new NodeIO(),A='/home/claude/nachtfron/assets/',C=new Map(),lade=async f=>C.get(f)||(C.set(f,await io.read(A+f+'.glb')),C.get(f));
const doc=new Document(),buf=doc.createBuffer(),sc=doc.createScene();const mk=(n,r,m)=>doc.createMaterial(n).setRoughnessFactor(r).setMetallicFactor(m).setDoubleSided(true);
execSync(`ffmpeg -y -loglevel error -i ${A}glasa.jpg -i ${A}glasb.jpg -i ${A}glasc.jpg -filter_complex "[0]scale=340:512[a];[1]scale=340:512[b];[2]scale=344:512[c];[a][b][c]hstack=3" -frames:v 1 -update 1 -q:v 4 glas.jpg`);
const MA={stein:mk('NFStein',.85,0),metall:mk('NFMetall',.38,.55),glut:mk('NFGlut',.9,0).setEmissiveFactor([1,.42,.07]),glas:mk('NFGlas',.4,0)};
const tex=doc.createTexture('glas').setImage(fs.readFileSync('glas.jpg')).setMimeType('image/jpeg');MA.glas.setBaseColorTexture(tex).setEmissiveTexture(tex).setEmissiveFactor([.55,.55,.55]);
const F={gold:[.78,.5,.17],messing:[.7,.46,.18],iron:[.2,.2,.24],black:[.09,.085,.11],steel:[.62,.66,.74],tin:[.78,.8,.86],wood:[.26,.15,.08],lava:[1,.5,.1],feuer:[1,.55,.14],stone:[.56,.54,.6],wall:[.62,.59,.63],ziffer:[.93,.86,.66],floor:[.4,.38,.42],wax:[.92,.86,.7],dark:[.13,.12,.16],blue:[.16,.2,.34],rag:[.33,.25,.2],roof:[.24,.27,.38]};
const ART={gold:'metall',messing:'metall',iron:'metall',steel:'metall',tin:'metall',lava:'glut',feuer:'glut',glasa:'glas',glasb:'glas',glasc:'glas'};
// teile: [Datei, Knoten-Regex, Dreiecksfilter(x,y,z)?]; mitte: Bezugspunkt; ziel: Dreiecke je Material
async function bau(name,teile,{mitte=[0,0,0],s=1,ziel=3000,farbe={},fehler=.01}={}){const G={};
 for(const [f,re,ok] of teile){const d=await lade(f);for(const n of d.getRoot().listNodes()){const m=n.getMesh();if(!m||!re.test(n.getName()))continue;for(const p of m.listPrimitives()){const mat=p.getMaterial().getName(),art=ART[mat]||'stein',g=G[art]||(G[art]={P:[],N:[],K:[],U:[],I:[]}),P=p.getAttribute('POSITION'),N=p.getAttribute('NORMAL'),U=p.getAttribute('TEXCOORD_0'),I=p.getIndices().getArray(),ab=new Map(),v=[],w=[],u=[];
   const get=i=>P.getElement(i,[]);for(let i=0;i<I.length;i+=3){if(ok){const a=get(I[i]),b=get(I[i+1]),c=get(I[i+2]);if(![a,b,c].every(q=>ok(...q)))continue;}
    for(let k=0;k<3;k++){const j=I[i+k];let q=ab.get(j);if(q===undefined){q=g.P.length/3;ab.set(j,q);P.getElement(j,v);N.getElement(j,w);g.P.push((v[0]-mitte[0])*s,(v[1]-mitte[1])*s,(v[2]-mitte[2])*s);g.N.push(...w);const c=farbe[mat]||F[mat]||[.5,.5,.5],h=.74+.26*(w[1]*.5+.5);g.K.push(c[0]*h,c[1]*h,c[2]*h);if(art==='glas'){U.getElement(j,u);const o='abc'.indexOf(mat[4]);g.U.push((o+Math.min(.995,Math.max(.005,((u[0]%1)+1)%1||(u[0]>0?.995:.005))))/3,u[1]);}}g.I.push(q);}}}}}
 const mesh=doc.createMesh(name);let info='';for(const [art,g] of Object.entries(G)){if(!g.I.length)continue;let I=new Uint32Array(g.I);const n0=I.length/3,P=new Float32Array(g.P),K=new Float32Array(g.K);
  if(art!=='glas'&&n0>ziel){// gleiche Ecken fuer die Vereinfachung zusammenlegen
   const m=new Map(),r=new Uint32Array(P.length/3);for(let i=0;i<r.length;i++){const k=[0,1,2].map(j=>Math.round(P[i*3+j]*400)).join()+[0,1,2].map(j=>Math.round(g.N[i*3+j]*2)).join();const q=m.get(k);if(q===undefined)m.set(k,r[i]=i);else r[i]=q;}I=I.map(i=>r[i]);
   let [q]=MS.simplifyWithAttributes(I,P,3,K,3,[.3,.3,.3],null,ziel*3,fehler,[]);if(q.length>ziel*3.9)[q]=MS.simplifySloppy(I,P,3,null,ziel*3,fehler*3);I=q;}
  const ab=new Map(),J=[...I].map(v=>{let q=ab.get(v);if(q===undefined)ab.set(v,q=ab.size);return q;}),src=[...ab.keys()],pick=(a,n)=>new Float32Array(src.flatMap(v=>[...a.slice(v*n,v*n+n)])),acc=(t,a)=>doc.createAccessor().setType(t).setArray(a).setBuffer(buf);
  const pr=doc.createPrimitive().setMaterial(MA[art]).setIndices(acc('SCALAR',src.length<65536?new Uint16Array(J):new Uint32Array(J))).setAttribute('POSITION',acc('VEC3',pick(g.P,3))).setAttribute('NORMAL',acc('VEC3',new Float32Array(pick(g.N,3))));
  if(art==='glas')pr.setAttribute('TEXCOORD_0',acc('VEC2',pick(g.U,2)));else pr.setAttribute('COLOR_0',acc('VEC3',new Uint8Array(pick(g.K,3).map(x=>Math.round(Math.min(1,x)*255)))).setAttribute?.('x')||acc('VEC3',new Uint8Array(pick(g.K,3).map(x=>Math.round(Math.min(1,x)*255)))).setNormalized(true));
  mesh.addPrimitive(pr);info+=` ${art} ${n0}>${I.length/3}`;}
 sc.addChild(doc.createNode(name).setMesh(mesh));console.log(name,info);}
const box=(a,b,c,d,e,f)=>(x,y,z)=>x>a&&x<d&&y>b&&y<e&&z>c&&z<f;
await bau('NF_Glocke',[['under_lo',/prop_sbell/]],{ziel:1500});
await bau('NF_Kessel',[['under_lo',/forge_(black|iron|lava)/,box(-11.3,-25,-330.6,-5.9,-8,-325.4)]],{mitte:[-8.75,-23.8,-328],ziel:1800});
await bau('NF_Grossglocke',[['under_lo',/pit_(gold|iron)/,box(-4,-21,-384,4,-6,-376)]],{mitte:[0,-13,-380],ziel:2400});
await bau('NF_Rad30',[['tower',/prop_rad30/]],{ziel:2200});await bau('NF_Rad18',[['tower',/prop_rad18/]],{ziel:1700});await bau('NF_Rad12',[['tower',/prop_rad12/]],{ziel:1400});
await bau('NF_Pendel',[['tower',/prop_pend/]],{ziel:1200});
await bau('NF_Uhr',[['tower',/clock_(ziffer|messing|gold)/,box(-3.6,47.6,-486.4,3.6,55.4,-485)]],{mitte:[0,51.6,-485.7],ziel:2600});
await bau('NF_Orgel',[['castle_lo',/boss_(tin|gold|wood|black)/,box(-9,4.9,-194,9,26,-188)]],{mitte:[0,5,-191],ziel:3000,farbe:{wood:[.42,.22,.1]}});
await bau('NF_Garg',[['garg_lo',/^gargM$/]],{ziel:2600,farbe:{black:[.36,.36,.42],blue:[.42,.42,.5],dark:[.32,.32,.38],rag:[.4,.38,.42],stone:[.6,.59,.64]}});
await bau('NF_Waechter',[['warden',/^wardenM$/]],{ziel:4200,farbe:{bone:[.9,.85,.72],cloth:[.2,.16,.3],cloth2:[.28,.22,.4]}});
{const aus=(x,y,z)=>Math.hypot(x,z+660)>10.8||y>41;await bau('NF_Glasturm',[['glasturm_lo',/glas_(glasa|glasb|glasc|wall|black)/,aus],['glasturm_lo',/glas_(stone|gold)/,(x,y,z)=>Math.hypot(x,z+660)>12.2]],{mitte:[0,-.2,-660],ziel:7000,fehler:.02,farbe:{wall:[.8,.77,.8],stone:[.86,.83,.85],black:[.2,.24,.4]}});}
await io.write('/home/claude/zipflhosn-karts/assets/nacht.glb',doc);console.log(fs.statSync('/home/claude/zipflhosn-karts/assets/nacht.glb').size);
