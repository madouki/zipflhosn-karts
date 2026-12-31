// R164 Riesen-Quetschkommode (Bierstrasse): Balgzug im Takt, Wind, Tasten auf der Fahrbahn. Rein, ohne Three. b = Schlaege der Polka (162/min)
export const QU={d:960,lang:56,hub:7,takt:8,falten:15,bpm:162,tasten:[-2.6,-1.2,1,2.8,3.2,1.8,-.4],erste:7,schritt:7,halb:1.9,tief:2.9,ton:[0,4,7,12,7,4,12],voll:5};
const mod=(a,n)=>((a%n)+n)%n;
/** Balgzug: +1 ganz auseinander, -1 ganz zusammen; weich, je Takt einmal hin und her */
export const zug=b=>Math.cos(mod(b,QU.takt)/QU.takt*Math.PI*2);
/** Laenge des Balgs in Metern */
export const balg=b=>QU.lang+QU.hub*zug(b);
/** Luftstoss: beim Zusammendruecken kraeftiger Rueckenwind, beim Aufziehen leichter Sog. m/s^2 */
export function wind(b){const v=Math.sin(mod(b,QU.takt)/QU.takt*Math.PI*2);return v>0?9*v:1.6*v;}
/** Lage der Falte i laengs, 0..Laenge */
export const falteAt=(i,b)=>balg(b)*(i+.5)/QU.falten;
export const tasteAt=i=>QU.erste+i*QU.schritt;
/** Welche Taste liegt unter dem Kart? -1 = keine. rel = Meter ab Eingang */
export function taste(rel,off){const i=Math.round((rel-QU.erste)/QU.schritt);return i>=0&&i<QU.tasten.length&&Math.abs(rel-tasteAt(i))<QU.tief&&Math.abs(off-QU.tasten[i])<QU.halb?i:-1;}
/** Gegner: folgt dem Schwung der Tasten, 9 m voraus */
export function quetschSpur(line,rel,gut=true){const n=QU.tasten.length;if(!gut||rel<-24||rel>tasteAt(n-1))return line;const u=Math.max(0,Math.min(n-1,(rel+9-QU.erste)/QU.schritt)),i=Math.min(n-2,Math.floor(u));return QU.tasten[i]+(QU.tasten[i+1]-QU.tasten[i])*(u-i);}
