// R168 Schildwächter (Riesendom): steht breitbeinig über der Fahrbahn, sein Schild liegt flach auf der Straße. Wer draufrollt, wird hochgeworfen. Rein, ohne Three. u = Sekunden seit dem Wurf
export const WA={d:207,vor:-13,r:6.9,rauf:.16,oben:.55,runter:1.15,hoch:12,kipp:.42,innen:2.4,vy:15.5,bein:14.5,scharf:.5};
const glatt=k=>{k=Math.max(0,Math.min(1,k));return k*k*(3-2*k);};
/** Hub des Schilds 0..1 */
export function hub(u){if(!(u>=0))return 0;if(u<WA.rauf)return Math.sin(u/WA.rauf*Math.PI/2);if(u<WA.rauf+WA.oben)return 1;return 1-glatt((u-WA.rauf-WA.oben)/WA.runter);}
export const dauer=WA.rauf+WA.oben+WA.runter;
export const bereit=u=>!(u>=0)||u>dauer-.12;
/** a = Meter laengs ab dem Waechter (minus = davor), o = Meter quer. 0 daneben, 1 Rand, 2 Mitte */
export function aufSchild(a,o){const l=Math.hypot(a-WA.vor,o);if(l>WA.r||a<WA.vor-1.5)return 0;return Math.abs(o)<=WA.innen?2:1;}
/** Gegner zielen auf die Mitte, schwache halten die Spur; an den Beinen fuehrt jeder vorbei */
export function schildSpur(line,a,id=0,gut=true){if(a<-62||a>4)return line;const l=gut?((id*7)%5-2)*.8:line;return Math.max(-8,Math.min(8,l));}
