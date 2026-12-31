// R167 Rührgustl (Schoko-Matsch): riesige Küchenmaschine rührt das Matschfeld. Der Besen kreist im Takt, der Strudel zieht mit: auf der einen Seite Schub, auf der anderen Gegenstrom. Rein, ohne Three. b = Schlaege
// Lage: a = Meter laengs zur Fahrt ab Feldmitte, o = Meter quer, + ist die Schubseite
export const RU={u:.5,bahn:9.5,besen:4.3,wirbel:22,takt:16,bpm:146,mit:12,gegen:4.5,spur:13.5};
const mod=(a,n)=>((a%n)+n)%n;
export const winkel=b=>mod(b,RU.takt)/RU.takt*Math.PI*2;
export function besenAt(b){const w=winkel(b);return {o:Math.cos(w)*RU.bahn,a:Math.sin(w)*RU.bahn};}
/** Stroemung in m/s an der Stelle (a,o): kreist um die Mitte, innen und am Rand still */
export function sog(a,o){const r=Math.hypot(a,o);if(r<.5||r>=RU.wirbel)return {a:0,o:0};const p=Math.sin(Math.PI*Math.pow(r/RU.wirbel,.8)),v=p*(o>0?RU.mit:RU.gegen+(RU.mit-RU.gegen)*Math.max(0,1+o/5));return {a:v*o/r,o:-v*a/r};}
export function trifft(a,o,b){const q=besenAt(b);return Math.hypot(a-q.a,o-q.o)<RU.besen+.9;}
/** Gegner: gute fahren aussen auf der Schubseite, weichen aber dem Besen aus, wenn er dort gerade durchkommt */
export function ruehrSpur(line,a,b,v,gut=true){if(!gut||a<-62||a>16)return line;const t=Math.max(0,-a)/Math.max(8,v)*RU.bpm/60;let nah=99;for(let k=-6;k<=6;k+=2){const q=besenAt(b+t+k/Math.max(8,v)*RU.bpm/60);nah=Math.min(nah,Math.hypot(k-q.a,RU.spur-q.o));}return nah<RU.besen+1.2?RU.spur+4.5:RU.spur;}
