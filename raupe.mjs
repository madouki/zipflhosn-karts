// R166 Riesenraupe (Neon-Pilzwald): kriecht quer ueber die Fahrbahn. Eine Welle laeuft durch den Leib: wo er hoch steht, faehrt man drunter durch, wo er liegt, federt er. Rein, ohne Three. b = Schlaege
export const RA={d:738,n:14,r:4.5,ab:4.9,kopf:17,lam:34,takt:16,tief:4.6,hoch:14.4,bpm:112,frei:3.1,halb:7.2};
const mod=(a,n)=>((a%n)+n)%n;
/** Hoehe der Leibmitte an der Stelle o (Meter neben der Mitte, + = Kopfseite). Buckel etwas breiter als die Taeler */
export function hoehe(o,b){const w=.5+.5*Math.sin((o/RA.lam-mod(b,RA.takt)/RA.takt)*Math.PI*2);return RA.tief+(RA.hoch-RA.tief)*w**.8;}
/** Luft zwischen Fahrbahn und Bauch */
export const luft=(o,b)=>hoehe(o,b)-RA.r;
export const offen=(o,b)=>luft(o,b)>RA.frei;
/** Lage des Glieds i: 0 haengt am Kopf, dann nach drueben */
export const gliedAt=i=>RA.kopf-6-i*RA.ab;
/** Gegner: zielt auf die Stelle, die bei der Ankunft am hoechsten steht; schwache Fahrer halten ihre Spur */
export function raupeSpur(line,b,gut=true){if(!gut||offen(line,b)&&luft(line,b)>5)return line;let best=line,w=-1e9;for(let o=-RA.halb+1;o<=RA.halb-1;o+=.8){const v=Math.min(luft(o,b),6)-Math.abs(o-line)*.12;if(v>w){w=v;best=o;}}return best;}
