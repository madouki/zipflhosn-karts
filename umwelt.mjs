// R142 Umwelt als Mitspieler: Gelaende, offene Plaetze, Stroemungen, Drehscheiben, Tueren, Lava/Flut, Pilzkappen, Aufwind, Zeiger, Etappen.
// Reine Rechnung ohne Three, damit testbar (umwelt.test.mjs). Laengen in Metern, Zeiten in Sekunden.
const TAU=Math.PI*2,mod=(a,n)=>((a%n)+n)%n,kl=(x,a,b)=>x<a?a:x>b?b:x,glatt=t=>{t=kl(t,0,1);return t*t*(3-2*t);};
// ---------- Hoehenprofil: Knoten [Meter,Hoehe], ringfoermig, ohne Ueberschwinger (Fritsch-Carlson)
export function bergProfil(knoten,L){const K=[...knoten].map(([d,h])=>[mod(d,L),h]).sort((a,b)=>a[0]-b[0]),n=K.length;if(!n)return ()=>0;if(n===1)return ()=>K[0][1];
 const dx=[],s=[],m=[];for(let i=0;i<n;i++){const a=K[i],b=K[(i+1)%n];dx[i]=Math.max(1e-3,mod(b[0]-a[0],L)||L);s[i]=(b[1]-a[1])/dx[i];}
 for(let i=0;i<n;i++){const p=s[(i-1+n)%n],q=s[i];m[i]=p*q<=0?0:2*p*q/(p+q);}
 return d=>{d=mod(d,L);let i=n-1;for(let k=0;k<n;k++)if(d>=K[k][0])i=k;else break;if(d<K[0][0])i=n-1;const j=(i+1)%n,t=kl(mod(d-K[i][0],L)/dx[i],0,1),t2=t*t,t3=t2*t;
  return K[i][1]*(2*t3-3*t2+1)+m[i]*dx[i]*(t3-2*t2+t)+K[j][1]*(3*t2-2*t3)+m[j]*dx[i]*(t3-t2);};}
// ---------- Gelaende: Hoehennetz aus Stuetzpunkten der Strecke. pts = [x,z,h,...], R = Inselradius, N = Zellen je Achse.
// Nah an der Strasse knapp unter ihr, dazwischen abstandsgewichtet, am Inselrand wieder null.
export const GEL={nah:15,fern:30,tief:.75};
// huegel: Hoehe der freien Kuppen weitab der Strasse, saat: Lage der Kuppen
export function gelaende(pts,R,N,saum=0,huegel=0,saat=0){const kup=(x,z)=>huegel*Math.max(0,.55+.5*Math.sin(x*.041+saat)*Math.cos(z*.037+saat*1.7)+.38*Math.sin(x*.083+z*.061+saat*.6)+.2*Math.sin(z*.13-x*.09));const H=new Float32Array((N+1)*(N+1)),st=2*R/N,rand=[];for(let i=0;i<40;i++)rand.push(Math.cos(i/40*TAU)*R*.985,Math.sin(i/40*TAU)*R*.985);
 for(let j=0;j<=N;j++)for(let i=0;i<=N;i++){const x=-R+i*st,z=-R+j*st,r=Math.hypot(x,z);if(r>=R*.985)continue;let sw=0,sh=0,bd=1e9,bh=0,nl=1e9;
  for(let k=0;k<pts.length;k+=3){const dx=x-pts[k],dz=z-pts[k+1],q=dx*dx+dz*dz,w=1/((q+16)*(q+16));sw+=w;sh+=w*pts[k+2];if(q<bd){bd=q;bh=pts[k+2];}if(q<GEL.nah*GEL.nah&&pts[k+2]<nl)nl=pts[k+2];}
  for(let k=0;k<rand.length;k+=2){const dx=x-rand[k],dz=z-rand[k+1],q=dx*dx+dz*dz,w=2.2/((q+16)*(q+16));sw+=w;}
  const frei=sh/sw,d=Math.sqrt(bd),n=(nl<1e8?Math.min(nl,bh):bh)-GEL.tief;H[j*(N+1)+i]=Math.max(0,n+(frei-n)*glatt((d-GEL.nah)/(GEL.fern-GEL.nah))+(huegel?kup(x,z)*glatt((d-21)/30):0))*glatt((R*.985-r)/(R*.05));}
 return {H,R,N,st};}
export function hoeheBei(G,x,z){const u=kl((x+G.R)/G.st,0,G.N-1e-4),v=kl((z+G.R)/G.st,0,G.N-1e-4),i=u|0,j=v|0,a=u-i,b=v-j,W=G.N+1,p=j*W+i,H=G.H;
 // wie die beiden Dreiecke im Netz (Diagonale von rechts oben nach links unten)
 return a+b<=1?H[p]+(H[p+1]-H[p])*a+(H[p+W]-H[p])*b:H[p+W+1]+(H[p+W]-H[p+W+1])*(1-a)+(H[p+1]-H[p+W+1])*(1-b);}
// ---------- Offene Plaetze: halbe Breite je Seite an der Stelle rel, weich auf die Strasse auslaufend
export const PLATZ={half:8.6,saum:26};
export function platzBreite(z,rel,off){if(rel<0||rel>z.span)return 0;const w=off<0?z.w[0]:z.w[1],k=glatt(rel/PLATZ.saum)*glatt((z.span-rel)/PLATZ.saum);return PLATZ.half+Math.max(0,w-PLATZ.half)*k;}
// Fahrspur eines KI-Fahrers auf dem Platz: jeder hat seine eigene, je Runde eine andere
export const platzSpur=(z,rel,id,runde)=>{const q=Math.sin(id*12.9898+runde*78.233+z.i*3.7)*43758.5453,u=(q-Math.floor(q))*2-1,b=Math.max(0,platzBreite(z,rel,u)-5),g=z.o?.gassen;/* Platz mit Zeilen: jeder nimmt eine Gasse */if(g)return Math.max(-b,Math.min(b,g[Math.min(g.length-1,Math.floor((u+1)/2*g.length))]));return u*Math.min(b,17);};
// ---------- Stroemung. art 'fluss': schnelle Ader, die sich schlaengelt. art 'band': drei Foerderbaender, eins schnell, eins rueckwaerts
export const STROM={ader:3.1,schnell:10,zurueck:-2.5,bandB:5.05,bandT:5.2,band:[11,3,-6],warn:.9};
export const aderX=(rel,t,ph=0)=>4.3*Math.sin(rel/27+ph+Math.sin(t*.33)*.55);
export function strom(art,rel,off,t,ph=0,k=1){if(art==='fluss'){const q=Math.abs(off-aderX(rel,t,ph));if(q>=STROM.ader*1.9)return STROM.zurueck*k;const f=1-glatt((q-STROM.ader*.75)/(STROM.ader*1.15));return (STROM.zurueck+(STROM.schnell-STROM.zurueck)*f)*k;}
 const b=bandSpur(off);return b<0?0:STROM.band[bandArt(b,t,ph)]*k;}
export const bandSpur=off=>Math.abs(off)>STROM.bandB*1.5?-1:kl(Math.floor(off/STROM.bandB+1.5),0,2);
export const bandArt=(b,t,ph=0)=>mod(b+Math.floor(t/STROM.bandT+ph),3);                 // 0 schnell, 1 langsam, 2 rueckwaerts
export const bandWarn=(t,ph=0)=>{const u=mod(t/STROM.bandT+ph,1)*STROM.bandT;return u>STROM.bandT-STROM.warn?(u-STROM.bandT+STROM.warn)/STROM.warn:0;};
export function schnellstesBand(t,ph=0){for(let b=0;b<3;b++)if(bandArt(b,t,ph)===0)return (b-1)*STROM.bandB;return 0;}
// ---------- Drehscheibe: Verschiebung eines Punkts (dx,dz ab Mitte) in dt Sekunden bei Winkeltempo w (um +y, wie Three)
export function scheibeSchub(dx,dz,w,dt,out={}){const a=w*dt,c=Math.cos(a),s=Math.sin(a);out.x=dx*c+dz*s-dx;out.z=-dx*s+dz*c-dz;return out;}
// ---------- Tueren: drei Durchgaenge, je Runde anders. 'gold' schiebt, 'auf' ist frei, 'zu' muss man auframmen
export const TUER={off:[-5.15,0,5.15],half:2.55};
const REIHE=[['gold','zu','auf'],['auf','gold','zu'],['zu','auf','gold'],['auf','zu','gold'],['gold','auf','zu'],['zu','gold','auf']];
export const tuerArt=(i,runde,k)=>REIHE[mod(i*2+runde*5+Math.floor(runde/2),6)][k];
export const tuerBei=off=>off<-2.575?0:off>2.575?2:0+1;
// ---------- Wandel: Lava kriecht ab einer Runde auf die Bahn, Flut kommt und geht. k 0..1 = wie weit
export const lavaK=(runde,ab,seit)=>runde<ab?0:runde>ab?1:glatt(seit/7);
export const flutK=(t,T=26,ph=0)=>{const u=mod(t/T+ph,1);return u<.36?0:u<.54?glatt((u-.36)/.18):u<.8?1:1-glatt((u-.8)/.2);};
// ---------- Pilzkappen: Absprung so, dass man bei diesem Tempo auf der naechsten landet
export const kappenSprung=(v,dx,dh,g)=>{const T=dx/Math.max(13,v);return kl(dh/T+g*T/2,8,19);};
export const aufKappe=(dd,doff,r)=>dd*dd+doff*doff<=r*r;
// ---------- Aufwind: haelt das Kart in der Luft und hebt es
export const aufwindVy=(vy,dt)=>Math.min(9.5,Math.max(vy,-2)+62*dt);
// ---------- Uhrzeiger: trifft der Zeiger (Winkel a, Laenge l) den Punkt? Abstand quer zum Zeiger
export function zeigerAbstand(dx,dz,a,l){const ux=Math.sin(a),uz=Math.cos(a),s=dx*ux+dz*uz;if(s<3||s>l)return 99;return dx*uz-dz*ux;}
// ---------- Etappe: eine lange Fahrt von A nach B in drei Abschnitten statt drei Runden
export const abschnitt=(d,ziel,n)=>kl(Math.floor(Math.max(0,d)/(ziel/n))+1,1,n);
