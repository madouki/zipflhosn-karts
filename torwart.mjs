// R172 Riesentorwart (Vollgas Kaisersleise): ein haushoher Teufel huetet das Tor am Stadionausgang. Er holt Schwung und hechtet dann in eine Ecke, die andere ist frei. Rein, ohne Three. b = Schlaege
export const TW={d:972,halb:12.5,hoch:14,takt:8,bpm:172,holt:2,wirft:3.5,liegt:4.1,auf:6.1,steh:3.2,von:.8,bis:13.5,muster:[1,-1,-1,1,1,-1,1,1,-1,1,-1,-1,1,-1,1]};
const mod=(a,n)=>((a%n)+n)%n,glatt=k=>{k=Math.max(0,Math.min(1,k));return k*k*(3-2*k);};
/** s = Ecke (+1/-1), x = Standort quer, holt 0..1 = Schwung, wurf 0..1 = 1 liegt in der Ecke */
export function haltung(b){const n=Math.floor(b/TW.takt),u=mod(b,TW.takt),s=TW.muster[mod(n,TW.muster.length)],holt=glatt((u-TW.holt)/(TW.wirft-TW.holt))*(1-glatt((u-TW.wirft)/.4)),wurf=u<TW.wirft?0:u<TW.liegt?1-(1-(u-TW.wirft)/(TW.liegt-TW.wirft))**2:u<TW.auf?1:1-glatt((u-TW.auf)/(TW.takt-TW.auf));return {s,holt,wurf,x:Math.sin(b*Math.PI/2)*1.6*(1-holt)*(1-wurf)-s*holt*1.6};}
/** Steht oder liegt er hier im Weg? */
export function haelt(o,b){const h=haltung(b);if(h.wurf>.45)return o*h.s>TW.von&&o*h.s<TW.bis;return Math.abs(o-h.x)<TW.steh;}
/** Gegner: gute lesen die Ecke und nehmen die andere, schwache halten ihre Spur */
export function torSpur(line,a,b,v,id=0,gut=true){if(a<-66||a>6)return line;const f=TW.bpm/60,t=Math.max(0,-a)/Math.max(10,v);if(!gut)return Math.max(-9.5,Math.min(9.5,line));let best=line,w=-1e9;for(const o of [-7.6,-5.6,5.6,7.6]){let q=-Math.abs(o-line)*.08+((id*13)%7)*.01*Math.sign(o);for(const e of [-.2,-.1,0,.1,.2])for(const g of [-1.2,0,1.2])if(haelt(o+g,b+(t+e)*f))q-=1;if(q>w){w=q;best=o;}}return best;}
