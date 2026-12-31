// R151 Riesensaurier im Goldrausch-Canyon: Takt des Mauls und Trefferregeln. Rein, ohne Three. Zeit in Sekunden.
export const MAUL={T:5.2,offen:3.1,warn:.55,zu:.6,lang:25,frei:7.6,winkel:.44};
const glatt=k=>{k=Math.max(0,Math.min(1,k));return k*k*(3-2*k);};
const zeit=t=>((t%MAUL.T)+MAUL.T)%MAUL.T;
/** 1 = offen, 0 = zu. Schnappt in 0,14 s zu und geht langsam wieder auf. */
export function maulAuf(t){const u=zeit(t),a=MAUL.offen+MAUL.warn;if(u<a)return 1;if(u<a+.14)return 1-((u-a)/.14)**2;if(u<a+.14+MAUL.zu)return 0;return glatt((u-a-.14-MAUL.zu)/(MAUL.T-a-.14-MAUL.zu));}
/** Zittern kurz vor dem Schnappen, 0..1 */
export function maulWarn(t){const u=zeit(t)-MAUL.offen;return u>0&&u<MAUL.warn?u/MAUL.warn:0;}
/** rel = Meter hinter dem Kiefergelenk (negativ: davor), der Schaedel liegt von -lang bis 0. */
export const imMaul=(rel,off)=>rel>-MAUL.lang-2&&rel<-3&&Math.abs(off)<MAUL.frei;
export const maulBeisst=(t,rel,off)=>imMaul(rel,off)&&maulAuf(t)<.3;
/** Spur fuer Gegner: durchs offene Maul mittig, sonst aussen vorbei. */
export function maulSpur(line,t){const zu=maulAuf(t)<.75||maulWarn(t)>0;if(!zu&&Math.abs(line)<8)return Math.max(-3.2,Math.min(3.2,line));return Math.abs(line)<14.5?(line>=0?14.5:-14.5):line;}
