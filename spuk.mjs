// R108 Ballvilla (Strecke 4): Rechnung fuer Irrlichter-Schlangen und Walzer-Gspenster. Rein, ohne Three.
export const IRR={n:7,gap:8,need:5,r:2.7,amp:4.6};
// Querversatz des i-ten Irrlichts: die Kette schlaengelt sich langsam, Nachbarn liegen dicht beieinander und bleiben so in einem Zug fahrbar
export const irrOff=(i,t,ph)=>IRR.amp*Math.sin(t*.45+ph+i*.42);
export const irrTone=n=>440*Math.pow(2,[0,3,7,10,12,15,19,22][Math.min(n,7)]/12); // Moll mit kleiner Septime
// Punkte einer Kette: Bits je Licht, damit nichts doppelt zaehlt
export const irrTake=(mask,i)=>mask&(1<<i)?mask:mask|1<<i;
export const irrCount=mask=>{let n=0;for(let m=mask;m;m>>=1)n+=m&1;return n;};
export const irrWin=mask=>irrCount(mask)>=IRR.need;
// Walzerpaare: gleichmaessig versetzt, damit immer mindestens eine breite Gasse offen bleibt
export const WALZER={n:3,gap:9.5,amp:5.4,spd:.62};
export const walzPh=k=>k*2.1;
