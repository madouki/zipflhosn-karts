// R132 Aufgaben der freien Welt: zwoelf Spiele, eins je Region. Reine Rechnung ohne Three (aufgaben.test.mjs).
// neueAufgabe(def,{x,z,...}) legt den Zustand an, aufgabeStep(S,k,dt) rechnet ein Bild weiter und liefert Ereignisse:
//   'plus' Fortschritt, 'minus' Fehler, 'zeig' Glockenfolge zeigt eine Glocke, 'fertig' geschafft, 'aus' Zeit um.
export const RAUM=52;
export const AUFGABEN=Object.freeze([
 {ti:0,art:'herde',name:'Schafe eintreiben',tipp:'Treib alle Schafe in den Kreis',n:5,zeit:[28,42,75]},
 {ti:1,art:'jagd',name:'Goldlore stoppen',tipp:'Ramm die flüchtende Lore',n:3,zeit:[12,22,50]},
 {ti:2,art:'drift',name:'Drift-Party',tipp:'Drifte im Leuchtkreis',n:7,zeit:[15,23,45]},
 {ti:3,art:'geister',name:'Geister fangen',tipp:'Fahr durch alle Irrlichter',n:8,zeit:[24,36,60]},
 {ti:4,art:'sprung',name:'Vulkansprung',tipp:'Über die Pauke, so weit du kannst',n:1,zeit:[60,60,60],weit:[52,42,30]},
 {ti:5,art:'liefern',name:'Frisch gezapft',tipp:'Bring das Bier ins Festzelt, ohne anzustoßen',n:1,tempo:[24,19,13]},
 {ti:6,art:'ballons',name:'Ballons platzen',tipp:'Lass alle Ballons platzen',n:12,zeit:[24,36,60]},
 {ti:7,art:'tore',name:'Zwölf Uhr',tipp:'Fahr die Stunden der Reihe nach ab',n:12,zeit:[18,27,50]},
 {ti:8,art:'schatz',name:'Schatzsuche',tipp:'Wird es wärmer oder kälter?',n:3,zeit:[30,50,90]},
 {ti:9,art:'stock',name:'Eisstockschießen',tipp:'Schieb den Eisstock ins Ziel',n:1,zeit:[15,30,60]},
 {ti:10,art:'glocken',name:'Glockenspiel',tipp:'Merk dir die Reihenfolge',n:5,zeit:[20,32,70]},
 {ti:11,art:'torte',name:'Kirschen für die Torte',tipp:'Hol jede Kirsche einzeln zur Torte',n:4,zeit:[32,46,80]}]);
const TAU=Math.PI*2,hyp=Math.hypot,klemm=(v,a,b)=>Math.max(a,Math.min(b,v));
const zufall=s=>()=>((s=(s*16807)%2147483647)-1)/2147483646;
/** Sterne nach Zeit (kleiner ist besser), Sprungweite (groesser ist besser) oder Schnitttempo der Lieferung. */
export function sterne(S){const d=S.def;if(d.art==='sprung')return d.weit.findIndex(w=>S.weite>=w)<0?0:3-d.weit.findIndex(w=>S.weite>=w);const g=S.grenzen,i=g.findIndex(q=>S.t<=q);return i<0?0:3-i;}
/** o: {x,z} Mitte der Spielwiese, seed, ziel {x,z} (nur Lieferung). */
export function neueAufgabe(def,o){const r=zufall(1000+def.ti*97+(o.seed||0)),S={def,x:o.x,z:o.z,t:0,got:0,aus:false,items:[],grenzen:def.zeit?[...def.zeit]:null},P=(a,q)=>({x:o.x+Math.sin(a)*q,z:o.z+Math.cos(a)*q,da:true});
 if(def.art==='ballons'||def.art==='geister')for(let i=0;i<def.n;i++)S.items.push({...P(i*2.4+r()*.5,12+i/(def.n-1)*32),ph:r()*TAU});
 else if(def.art==='tore')for(let i=0;i<12;i++)S.items.push(P(Math.PI-(i+1)/12*TAU,37));
 else if(def.art==='herde'){for(let i=0;i<def.n;i++)S.items.push({...P(i/def.n*TAU+r()*.4,26+r()*9),h:r()*TAU,f:0,drin:false});S.zielR=10.5;}
 else if(def.art==='jagd')S.items.push({...P(0,36),w:0,cd:0,v:17});
 else if(def.art==='schatz'){S.items.push(P(r()*TAU,16+r()*28));S.rnd=r;S.warm=0;}
 else if(def.art==='stock'){S.items.push({...P(Math.PI,20),vx:0,vz:0,cd:0});S.zielP=P(0,30);S.zielR=7.5;}
 else if(def.art==='glocken'){for(let i=0;i<4;i++)S.items.push({...P(i/4*TAU+TAU/8,24),i});S.folge=[];let v=-1;for(let i=0;i<def.n;i++){let k=Math.floor(r()*4);if(k===v)k=(k+1)%4;S.folge.push(k);v=k;}S.zeig=0;S.zt=.9;S.auf=-1;S.cd=0;}
 else if(def.art==='torte'){for(let i=0;i<def.n;i++)S.items.push(P(i/def.n*TAU+.6+r()*.4,40));S.hat=false;S.zielR=9;}
 else if(def.art==='liefern'){S.zielP={x:o.ziel.x,z:o.ziel.z};S.voll=1;const L=hyp(o.ziel.x-o.x,o.ziel.z-o.z);S.grenzen=def.tempo.map(v=>Math.round(L/v+4));}
 else if(def.art==='sprung'){S.von=null;S.weite=0;}
 S.limit=S.grenzen[2];return S;}
/** k: {x,z,vx,vz,speed,drift,air,bump}. Bewegte Dinge (Schafe, Lore, Stock) rechnen hier mit. */
export function aufgabeStep(S,k,dt){const E=[],d=S.def,plus=()=>{S.got++;E.push('plus');};if(S.aus)return E;
 const zeigt=d.art==='glocken'&&S.zeig<S.folge.length;if(!zeigt)S.t+=dt;const nah=(q,r)=>hyp(k.x-q.x,k.z-q.z)<r;
 if(d.art==='ballons'||d.art==='geister'){for(const q of S.items){if(!q.da)continue;if(d.art==='geister'){q.ph+=dt*.5;q.x+=Math.sin(q.ph*2.1)*2.6*dt;q.z+=Math.cos(q.ph*1.7)*2.6*dt;}if(nah(q,4)){q.da=false;plus();}}}
 else if(d.art==='tore'){const q=S.items[S.got];if(q&&nah(q,6)){q.da=false;plus();}}
 else if(d.art==='drift'){if(k.drift&&!k.air&&nah(S,RAUM)){const a=Math.floor(S.got);S.got+=dt;if(Math.floor(S.got)>a)E.push('plus');}}
 else if(d.art==='herde'){let n=0;for(const q of S.items){const dx=q.x-k.x,dz=q.z-k.z,l=hyp(dx,dz)||1,m=hyp(q.x-S.x,q.z-S.z);q.drin=m<S.zielR;
   if(q.drin){n++;q.f=Math.max(0,q.f-dt*3);if(m>S.zielR*.5){q.h=Math.atan2(S.x-q.x,S.z-q.z);q.x+=Math.sin(q.h)*3*dt;q.z+=Math.cos(q.h)*3*dt;}continue;}
   if(l<15){q.f=1;q.h=Math.atan2(dx,dz);}else q.f=Math.max(0,q.f-dt*1.3);const v=q.f*9.5;let nx=q.x+Math.sin(q.h)*v*dt,nz=q.z+Math.cos(q.h)*v*dt;const R=hyp(nx-S.x,nz-S.z);if(R>RAUM-6){const s=(RAUM-6)/R;nx=S.x+(nx-S.x)*s;nz=S.z+(nz-S.z)*s;const seit=q.x*0+Math.sign((nx-S.x)*Math.cos(q.h)-(nz-S.z)*Math.sin(q.h))||1;nx-=(nz-S.z)/R*seit*3*dt*(q.f>0?1:0);nz+=(nx-S.x)/R*seit*3*dt*(q.f>0?1:0);}q.x=nx;q.z=nz;}
  while(S.got<n)plus();S.got=n;}
 else if(d.art==='jagd'){const q=S.items[0];q.cd=Math.max(0,q.cd-dt);const v=q.v+(q.cd>0?4:0);q.w+=v*dt/36;const R=33+7*Math.sin(q.w*3),ox=q.x,oz=q.z;q.x=S.x+Math.sin(q.w)*R;q.z=S.z+Math.cos(q.w)*R;q.h=Math.atan2(q.x-ox,q.z-oz);if(q.cd<=0&&nah(q,4)){q.cd=2.2;plus();}}
 else if(d.art==='schatz'){const q=S.items[0],l=hyp(k.x-q.x,k.z-q.z);S.warm=klemm(1-(l-4)/46,0,1);if(l<4.6){S.fund={x:q.x,z:q.z};plus();if(S.got<d.n){let a,r;do{a=S.rnd()*TAU;r=14+S.rnd()*32;q.x=S.x+Math.sin(a)*r;q.z=S.z+Math.cos(a)*r;}while(hyp(q.x-k.x,q.z-k.z)<26);}}}
 else if(d.art==='stock'){const q=S.items[0];q.cd=Math.max(0,q.cd-dt);const dx=q.x-k.x,dz=q.z-k.z,l=hyp(dx,dz)||1;if(l<4.1&&q.cd<=0){const nx=dx/l,nz=dz/l,vn=(k.vx-q.vx)*nx+(k.vz-q.vz)*nz;if(vn>0){q.vx+=nx*vn*.9;q.vz+=nz*vn*.9;q.cd=.12;E.push('stoss');}q.x=k.x+nx*4.1;q.z=k.z+nz*4.1;}
  const br=Math.exp(-dt*.75);q.vx*=br;q.vz*=br;q.x+=q.vx*dt;q.z+=q.vz*dt;const R=hyp(q.x-S.x,q.z-S.z);if(R>RAUM-3){const nx=(q.x-S.x)/R,nz=(q.z-S.z)/R,vn=q.vx*nx+q.vz*nz;q.x=S.x+nx*(RAUM-3);q.z=S.z+nz*(RAUM-3);if(vn>0){q.vx-=nx*vn*1.6;q.vz-=nz*vn*1.6;}}
  if(hyp(q.x-S.zielP.x,q.z-S.zielP.z)<S.zielR&&hyp(q.vx,q.vz)<9)plus();}
 else if(d.art==='glocken'){if(zeigt){S.zt-=dt;if(S.zt<=0){S.auf=S.folge[S.zeig++];S.zt=.62;E.push('zeig');}}
  else{S.cd=Math.max(0,S.cd-dt);let i=-1;S.items.forEach((q,j)=>{if(nah(q,5.2))i=j;});if(i<0)S.drauf=-1;else if(i!==S.drauf){S.drauf=i;S.auf=i;if(i===S.folge[S.got])plus();else{S.got=0;S.zeig=0;S.zt=1.1;E.push('minus');}}}}
 else if(d.art==='torte'){if(S.hat){if(nah(S,S.zielR)){S.hat=false;plus();}}else for(const q of S.items)if(q.da&&nah(q,4)){q.da=false;S.hat=true;E.push('nimm');break;}}
 else if(d.art==='liefern'){if(k.bump>0){S.voll=Math.max(0,S.voll-.25*k.bump);E.push('minus');}if(S.voll<=.01){S.aus=true;E.push('aus');return E;}if(nah(S.zielP,11))plus();}
 else if(d.art==='sprung'){if(!S.von){if(k.air&&nah(S,8))S.von={x:k.x,z:k.z};}else{S.weite=hyp(k.x-S.von.x,k.z-S.von.z);if(!k.air){if(S.weite>=d.weit[2])plus();else{S.von=null;E.push('minus');}}}}
 if(S.got>=d.n){S.aus=true;S.sterne=Math.max(1,sterne(S));E.push('fertig');}
 else if(S.t>S.limit||(d.art!=='liefern'&&d.art!=='sprung'&&hyp(k.x-S.x,k.z-S.z)>RAUM+70)){S.aus=true;E.push('aus');}
 return E;}
/** Kurzer Stand fuer die Anzeige. */
export function aufgabeStand(S){const d=S.def;if(d.art==='schatz')return `${S.got}/${d.n} · ${S.warm>.86?'HEISS!':S.warm>.62?'warm':S.warm>.35?'lauwarm':'kalt'}`;if(d.art==='liefern')return `${Math.round(S.voll*100)} % voll`;if(d.art==='sprung')return S.von?`${Math.round(S.weite)} m`:'Los, spring!';if(d.art==='drift')return `${Math.min(100,Math.round(S.got/d.n*100))} %`;if(d.art==='glocken')return S.zeig<S.folge.length?'Pass auf …':`${S.got}/${d.n}`;if(d.art==='torte')return `${S.got}/${d.n}${S.hat?' · zur Torte!':''}`;if(d.art==='stock')return 'Schieb ihn ins Ziel';return `${Math.floor(S.got)}/${d.n}`;}
/** Ergebnis merken: [neuer Stand, verbessert?] */
export function merke(alt,ti,st){const o=alt||{},b=(o[ti]||0)<st;return [b?{...o,[ti]:st}:o,b];}
