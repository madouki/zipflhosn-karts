// R161 Wagnis-Steg: schmaler, erhoehter Balken am Fahrbahnrand. Auffahrt vorn, Absprung hinten; daneben laeuft die sichere Strasse.
// Reine Rechnung, damit sie ohne Bild getestet werden kann. x = Meter ab Beginn, q = Versatz quer von der Balkenmitte.
export const STEG={auf:11,hoch:1.7,halb:1.75,wand:.55,sprung:7.5,turbo:1.5,vor:42,frei:2.4};
export function stegHoehe(s,x,q){if(x<0||x>s.len||Math.abs(q)>STEG.halb)return 0;return STEG.hoch*Math.min(1,x/STEG.auf);}
// Seitenwand: wer unten faehrt, wird neben den Balken geschoben. Liefert den neuen Querversatz oder null
export function stegWand(s,x,q,hoehe){if(x<0||x>s.len)return null;const h=STEG.hoch*Math.min(1,x/STEG.auf),r=STEG.halb+.9;if(h<STEG.wand||hoehe>h-STEG.wand||Math.abs(q)>=r)return null;return (q*s.side<=0||s.zu?-s.side:Math.sign(q))*r;}
// Computer-Fahrer bleiben auf der freien Seite
export function stegLinie(s,x,line){if(x<-STEG.vor||x>s.len+2)return line;return line*s.side>STEG.frei?s.side*STEG.frei:line;}
