// R152 Riesenkrake in der Schildkroeten-Bucht: Takt der Arme, Biegung und Trefferregeln. Rein, ohne Three. Zeit in Sekunden.
export const KRAKE={T:4.6,hoch:2.5,warn:.65,schlag:.16,liegt:.55,glieder:11,lang:2.15,fuss:18,reicht:-1.5,versatz:1.25};
const glatt=k=>{k=Math.max(0,Math.min(1,k));return k*k*(3-2*k);};
const zeit=(t,i)=>(((t+i*KRAKE.versatz)%KRAKE.T)+KRAKE.T)%KRAKE.T;
/** 0 = Arm erhoben, 1 = Arm liegt quer auf dem Wasser */
export function armK(t,i){const K=KRAKE,u=zeit(t,i),a=K.hoch+K.warn;if(u<a)return 0;if(u<a+K.schlag)return ((u-a)/K.schlag)**2;if(u<a+K.schlag+K.liegt)return 1;return 1-glatt((u-a-K.schlag-K.liegt)/(K.T-a-K.schlag-K.liegt));}
/** Ausholen kurz vor dem Schlag, 0..1 */
export function armWarn(t,i){const u=zeit(t,i)-KRAKE.hoch;return u>0&&u<KRAKE.warn?glatt(u/KRAKE.warn):0;}
/** Neigung des j-ten Glieds gegen die Senkrechte (rad), positiv = zur Fahrrinne hin */
export function gliedWinkel(j,k,w,t,i){const oben=-.32+.05*j+.2*Math.sin(t*1.7+j*.55+i*1.9)*(j/KRAKE.glieder)-w*(.16+.05*j),unten=Math.min(1.72,.35+j*.52);return oben+(unten-oben)*k;}
/** Liegt der Arm dort, wo das Kart faehrt? side = Seite des Fusses, rel = Meter hinter dem Arm */
export const armTrifft=(k,side,rel,off)=>k>.8&&Math.abs(rel)<2.3&&off*side>KRAKE.reicht-.6&&off*side<KRAKE.fuss;
/** Welle vom Schlag schiebt an, wer knapp davor ist */
export const armWelle=(rel)=>rel>2.3&&rel<15;
/** Gegner weichen auf die freie Seite aus, wenn der Arm bei ihrer Ankunft unten ist */
export const krakeSpur=(line,side,t,i)=>armK(t,i)>.02||armWarn(t,i)>.4?(line*side>-4.6?-side*6:line):line;
