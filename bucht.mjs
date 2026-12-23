// R115 Schildkroeten-Bucht: Riesenschildkroeten als Trampoline. Zeit in Schlaegen des Calypso (138). Rein, ohne Three.
export const KR={bpm:138,abstand:21,n:4,r:3.5,hoch:2.3,spur:3.4,cyc:16};
/** Querlage einer Schildkroete: gemuetliches Pendeln, Nachbarn so versetzt, dass sie bei Renntempo (28 m/s) nacheinander an derselben Stelle stehen. */
export const kroeteX=(b,i=0)=>KR.spur*Math.sin((b/KR.cyc-i*.107)*Math.PI*2);
export const kroeteV=(b,i=0)=>KR.spur*Math.PI*2/KR.cyc*Math.cos((b/KR.cyc-i*.107)*Math.PI*2);
/** Trifft das Kart den Panzer? dx/dz in Metern, y = Hoehe des Karts ueber der Fahrbahn. */
export const kroeteTrifft=(dx,dz,y)=>dx*dx+dz*dz<KR.r*KR.r&&y<KR.hoch+1.6;
/** Absprung so, dass man bei gleichem Tempo auf dem naechsten Panzer landet. */
export function kroeteSprung(v,g){return Math.max(7.5,Math.min(14.5,g*KR.abstand/Math.max(12,v)/2));}
export const kroeteTon=n=>523.25*Math.pow(2,[0,4,7,12,16,19][Math.min(5,Math.max(0,n-1))]/12);
