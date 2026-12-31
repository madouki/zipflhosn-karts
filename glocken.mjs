// R118 Riesendom: Glockensprung. Blasebalg-Platte wirft das Kart hoch, dort schwingt eine Glocke quer zur Bahn. Zeit in Schlaegen (Toccata-Schnellpolka, 176). Rein, ohne Three.
export const GL={bpm:176,cyc:14,aus:3.4,vor:14,r:3.2,unten:2.0,oben:8.5,platte:3.5,toene:[0,4,7]};
/** Querlage der Glocke: ruhiges Pendeln, je Tor versetzt. */
export const glockeX=(b,ph=0)=>GL.aus*Math.sin((b/GL.cyc+ph)*Math.PI*2);
/** Ausschlag des Pendels in rad fuer Seillaenge l. */
export const glockeWinkel=(x,l)=>Math.asin(Math.max(-1,Math.min(1,x/l)));
/** Absprung: Scheitel genau unter der Glocke, begrenzt auf angenehme Hoehen. */
export const balgSprung=(v,g)=>Math.max(11.5,Math.min(17,g*GL.vor/Math.max(14,v)));
export const glockeTrifft=(dd,doff,y)=>Math.abs(dd)<=2.8&&Math.abs(doff)<=GL.r&&y>=GL.unten&&y<=GL.oben;
export const glockeTon=n=>261.63*Math.pow(2,GL.toene[((n%3)+3)%3]/12);
