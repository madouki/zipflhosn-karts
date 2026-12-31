// R155 Riesenkuh Resi auf der Almwiese: Takt der Hufe, Milchstrahl, Trefferregeln, Spur der Gegner. Rein, ohne Three. Zeit in Sekunden.
export const KUH={T:5.6,hub:4.2,huf:2.6,welle:6.6,beine:[[9,10],[-9,-10],[-9,10],[9,-10]],milchT:1.9,milchX:3.1,milchR:2.7,gasse:4.2,aussen:15.5};
const glatt=k=>{k=Math.max(0,Math.min(1,k));return k*k*(3-2*k);};
const zeit=(t,i)=>(((t-i*KUH.T/4)%KUH.T)+KUH.T)%KUH.T;
/** Hoehe des Hufs i ueber dem Boden, 0..1. Hebt sich 1 s lang, haelt kurz, stampft in 0,18 s herunter. Nie sind zwei Hufe zugleich ganz oben. */
export function hufH(t,i){const u=zeit(t,i);if(u<.85)return glatt(u/.85);if(u<1.15)return 1;if(u<1.33)return 1-((u-1.15)/.18)**2;return 0;}
/** Sekunden seit dem Aufstampfen (gross, solange der Huf oben ist) */
export function hufSeit(t,i){const u=zeit(t,i)-1.33;return u<0?99:u;}
/** Stosswelle: 0,3 s lang, waechst bis welle Meter */
export function wellenR(t,i){const u=hufSeit(t,i);return u<.3?KUH.huf+(KUH.welle-KUH.huf)*(u/.3):0;}
/** Huf ist im Weg: Kart steckt nicht unter einem erhobenen Huf */
export const hufSperrt=(t,i)=>hufH(t,i)<.5;
/** Aus welcher Zitze es gerade spritzt: -1 oder 1, k = Staerke 0..1 */
export function milch(t){const n=Math.floor(t/KUH.milchT),u=t/KUH.milchT-n;return {s:n%2?1:-1,k:glatt(u/.12)*glatt((1-u)/.12)};}
/** Gegner: unterm Bauch durch und den Strahl mitnehmen, sonst in weitem Bogen vorbei. ms = Seite des Strahls bei Ankunft */
export function kuhSpur(line,off,a,ms,gut=true){if(Math.abs(off)>12&&a<26||Math.abs(line)>13)return (line||off)<0?Math.min(line,-KUH.aussen):Math.max(line,13.6);return gut?ms*KUH.milchX:Math.max(-KUH.gasse,Math.min(KUH.gasse,line));}
