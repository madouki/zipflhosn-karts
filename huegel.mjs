// R111 Wiesnland: Huegel, Hoehenweg (Rundweg quer ueber die Wiese), Feldwege und Heuwagen-Verkehr. Reine Rechnung, ohne Three (huegel.test.mjs).
//   Huegel     weiche Kuppen h*(1-u^2)^2; kleine steile heben das Kart ab, grosse traegen es ueber den Kamm
//   Hoehenweg  geschlossener Rundweg um den Pilzberg, geht ueber die Haelfte der Huegel
//   Rallye     acht Tore auf dem halben Hoehenweg, auf Zeit
export const HG=Object.freeze({jump:26,kick:4.2,minV:19,weg:5.2,arena:[0,-205,85],wagen:5,wagenV:9,hupf:12.5,rallyeTore:8});
const TAU=Math.PI*2,mod=(a,n)=>((a%n)+n)%n;
/** Abstand des Hoehenwegs vom Pilzberg in Richtung a (atan2(x,z)). An der Arena (unten, a=PI) weicht er nach aussen aus. */
export function wegR(a){const w=Math.abs(Math.atan2(Math.sin(a-Math.PI),Math.cos(a-Math.PI))),k=Math.max(0,1-w/1.05);return 286+92*k*k*(3-2*k)+17*Math.sin(3*a+1)+10*Math.sin(5*a+.4);}
/** Rundweg in gleich langen Schritten: [{x,z,a}], a = Fahrtrichtung. */
export const hoehenweg=(step=4)=>rundweg(wegR,step);
/** Kuestenstrasse im Hinterland (R132), rund um die ganze Insel. */
export const kuesteR=a=>838+34*Math.sin(3*a+.7)+18*Math.sin(7*a+1);
export const kuestenweg=(step=5)=>rundweg(kuesteR,step);
function rundweg(R,step){const raw=[],N=2400;for(let i=0;i<=N;i++){const a=i/N*TAU,r=R(a);raw.push([Math.sin(a)*r,Math.cos(a)*r]);}
 const cum=[0];for(let i=1;i<=N;i++)cum.push(cum[i-1]+Math.hypot(raw[i][0]-raw[i-1][0],raw[i][1]-raw[i-1][1]));
 const L=cum[N],n=Math.round(L/step),out=[];for(let k=0,i=0;k<n;k++){const s=k/n*L;while(cum[i+1]<s)i++;const f=(s-cum[i])/(cum[i+1]-cum[i]);out.push({x:raw[i][0]+(raw[i+1][0]-raw[i][0])*f,z:raw[i][1]+(raw[i+1][1]-raw[i][1])*f});}
 for(let k=0;k<n;k++){const p=out[(k+n-1)%n],q=out[(k+1)%n];out[k].a=Math.atan2(q.x-p.x,q.z-p.z);}out.L=L;return out;}
export function wegAt(W,s){const n=W.length,u=mod(s/W.L,1)*n,i=Math.floor(u)%n,f=u-Math.floor(u),p=W[i],q=W[(i+1)%n],da=Math.atan2(Math.sin(q.a-p.a),Math.cos(q.a-p.a));return {x:p.x+(q.x-p.x)*f,z:p.z+(q.z-p.z)*f,a:p.a+da*f};}
/** Huegel: erst die auf dem Hoehenweg [Anteil, Radius, Hoehe, Seitversatz], dann die freien [Winkel, Abstand, Radius, Hoehe, Krone]. */
const AUF=[[.045,46,8.5,0],[.115,31,7,0],[.158,31,7.5,0],[.255,58,11,10],[.335,34,8,0],[.405,34,8,-4],[.63,52,10,-8],[.70,31,7.5,0],[.745,31,7,0],[.86,60,12,8],[.935,34,8.5,0]];
const FREI=[[.62,178,62,15,'muehle'],[2.02,186,48,11,'huette'],[4.32,182,58,14,'eiche'],[5.45,170,46,10,'huette2'],[1.2,398,42,9,'eiche'],[4.95,402,44,10,'eiche']];
export function huegelListe(W){const out=[];for(const [u,r,h,o] of AUF){const p=wegAt(W,u*W.L);out.push({x:p.x+Math.cos(p.a)*o,z:p.z-Math.sin(p.a)*o,r,h,s:u*W.L});}
 for(const [a,d,r,h,krone] of FREI)out.push({x:Math.sin(a)*d,z:Math.cos(a)*d,r,h,krone});return out;}
/** Hinterland (R132): Kuppen auf der Kuestenstrasse [Anteil, Radius, Hoehe] und freie Huegel dahinter [Winkel, Abstand, Radius, Hoehe, Krone]. */
const KAMM=[[.03,36,8.5],[.115,52,11],[.2,34,8],[.29,58,12],[.37,36,8.5],[.455,50,10.5],[.54,34,8],[.62,58,12],[.71,36,8.5],[.79,52,11],[.875,34,8],[.955,48,10]];
const KUPPEN=[[.35,940,58,15,'eiche'],[1.05,952,50,13,'muehle'],[1.7,945,56,16,'huette'],[2.35,948,52,13,'eiche'],[3.0,942,60,17,'muehle'],[3.6,950,50,13,'eiche'],[4.2,944,56,15,'huette2'],[4.8,950,52,14,'eiche'],[5.45,942,58,16,'muehle'],[6.0,952,48,12,'eiche']];
export function huegelAussen(K){const out=[];for(const [u,r,h] of KAMM){const p=wegAt(K,u*K.L);out.push({x:p.x,z:p.z,r,h,kueste:u*K.L});}
 for(const [a,d,r,h,krone] of KUPPEN)out.push({x:Math.sin(a)*d,z:Math.cos(a)*d,r,h,krone});return out;}
export function huegelH(H,x,z){let y=0;for(const q of H){const dx=x-q.x,dz=z-q.z,u=(dx*dx+dz*dz)/(q.r*q.r);if(u<1)y+=q.h*(1-u)*(1-u);}return y;}
/** Steigung in Richtung (ux,uz). */
export function huegelS(H,x,z,ux,uz){let s=0;for(const q of H){const dx=x-q.x,dz=z-q.z,u=(dx*dx+dz*dz)/(q.r*q.r);if(u<1)s+=-4*q.h*(1-u)*(dx*ux+dz*uz)/(q.r*q.r);}return s;}
/** Hebt das Kart hier ab? Kruemmung in Fahrtrichtung gegen die Haftung. */
export function huegelAb(H,x,z,vx,vz){const v=Math.hypot(vx,vz);if(v<HG.minV)return false;const ux=vx/v,uz=vz/v,e=2.5,k=(huegelH(H,x+ux*e,z+uz*e)-2*huegelH(H,x,z)+huegelH(H,x-ux*e,z-uz*e))/(e*e);return v*v*k<-HG.jump&&Math.abs(huegelS(H,x,z,ux,uz))<.16;}
/** Geschwungener Feldweg von A nach B: Bogen mit Seitversatz b (Anteil der Laenge). */
export function feldweg(A,B,b,step=5){const dx=B.x-A.x,dz=B.z-A.z,L=Math.hypot(dx,dz),n=Math.max(2,Math.ceil(L/step)),out=[];for(let i=0;i<=n;i++){const t=i/n,w=Math.sin(Math.PI*t)*b*L+Math.sin(TAU*t)*b*.45*L;out.push({x:A.x+dx*t+dz/L*w,z:A.z+dz*t-dx/L*w});}
 for(let i=0;i<=n;i++){const p=out[Math.max(0,i-1)],q=out[Math.min(n,i+1)];out[i].a=Math.atan2(q.x-p.x,q.z-p.z);}return out;}
/** Rallye-Tore: ab s0 ueber den halben Rundweg. */
export function rallyeTore(W,s0=0,n=HG.rallyeTore){const span=W.L*.5,out=[];for(let i=1;i<=n;i++){const s=s0+span*i/n;out.push({...wegAt(W,s),s});}out.span=span;return out;}
/** Muenzbogen ueber dem Kamm eines Weg-Huegels: Abstaende laengs und Hoehe ueber dem Boden. */
export const MBOGEN=[[-7,1.4],[-1,1.9],[5,2.9],[11,3.5],[17,3.2]];
