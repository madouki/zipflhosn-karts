// R154 Eisstock-Yeti auf dem Eisstock-See: Bahnen der Riesenstoecke, Trefferregeln, Ausweichspur. Rein, ohne Three. Zeit in Sekunden.
export const YETI={n:4,takt:2.7,tempo:21,r:3.3,bahnen:[-13,3,14,-5],daube:4.2,ring:13};
const T=YETI.n*YETI.takt;
/** Riesenstock i zur Zeit t auf einer Eisflaeche der Laenge span: rel = Meter ab Platzanfang (laeuft rueckwaerts), k = Sichtbarkeit 0..1 */
export function stockAt(t,i,span){const u=(((t-i*YETI.takt)%T)+T)%T,weg=u*YETI.tempo,von=span-26,bis=14,rel=von-weg,off=YETI.bahnen[i]+2.6*Math.sin(weg/34+i*1.7);const k=rel<bis?Math.max(0,1-(bis-rel)/9):Math.min(1,weg/7+.05);return {rel,off,k,u};}
/** Wie weit der Yeti ausholt: -1 = Arm hinten, +1 = Schub nach vorn, 0 = Ruhe */
export function schwung(t){const u=((t%YETI.takt)+YETI.takt)%YETI.takt,v=YETI.takt-u;if(u<.35)return 1-u/.35*.4;if(u<1)return .6*(1-(u-.35)/.65);if(v<.16)return -1+2*(1-v/.16);if(v<.9){const q=(.9-v)/.74;return -q*q*(3-2*q);}return 0;}
export const stockTrifft=(s,rel,off)=>s.k>.6&&Math.hypot(rel-s.rel,off-s.off)<YETI.r+1;
export const inDaube=(dx,off)=>Math.hypot(dx,off)<YETI.daube;
/** Gegner: weicht dem Stock aus, der als naechster auf der eigenen Spur entgegenkommt. v = eigenes Tempo */
export function yetiSpur(line,t,rel,v,span,breit=20){let best=null,ba=2.6;for(let i=0;i<YETI.n;i++){const a=stockAt(t,i,span);if(a.k<.3)continue;const zeit=(a.rel-rel)/(v+YETI.tempo);if(zeit<0||zeit>ba)continue;const s=stockAt(t+zeit,i,span);if(Math.abs(s.off-line)<YETI.r+2.6){best=s;ba=zeit;}}
 if(!best)return line;const w=YETI.r+3.2,a=best.off-w,b=best.off+w;return Math.abs(a-line)<Math.abs(b-line)?(a>-breit?a:b):(b<breit?b:a);}
