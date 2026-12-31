// R162 Greifautomat ueber dem Festplatz: Takt der Kralle, Fang und Wurf. Rein, ohne Three. b = Schlaege der Musik (180/min), t = Sekunden seit dem Fang
export const GR={takt:20,x:[0,8,0,-8],r:5.4,oben:21,unten:1.2,hebT:.6,hebH:14,hebV:12,wurf:42,vy:6.5,bpm:180};
const glatt=k=>{k=Math.max(0,Math.min(1,k));return k*k*(3-2*k);},mod=(a,n)=>((a%n)+n)%n;
/** Zustand der Kralle: x quer, h 0 oben..1 unten, auf 0..1 (Finger), warn 0..1 (Leuchtkreis), fang = Kreis ist scharf */
export function kralle(b){const n=Math.floor(b/GR.takt),u=mod(b,GR.takt),z=GR.x[mod(n,4)],a=GR.x[mod(n-1,4)];
 return {x:a+(z-a)*glatt(u/6),ziel:z,h:u<10?0:u<11?glatt(u-10):u<16?1:1-glatt((u-16)/2),auf:u<7?.35:u<8?.35+.65*glatt(u-7):u<16?1:1-glatt((u-16)/.6)*.65,warn:u<6?0:u<16?1:0,fang:u>=10.9&&u<16};}
/** Hub: Weg nach oben und nach vorn waehrend die Kralle haelt */
export function hub(t){const k=glatt(t/GR.hebT);return {y:GR.hebH*k,v:GR.hebV*k*k,fertig:t>=GR.hebT};}
/** Flugweite ab dem Loslassen bei Schwerkraft g auf ebenem Boden */
export const weite=g=>GR.wurf*(GR.vy+Math.sqrt(GR.vy*GR.vy+2*g*GR.hebH))/g;
/** Gegner: faehrt in den Kreis, wenn die Kralle bei der Ankunft unten steht. bAn = Schlag bei Ankunft */
export function greifSpur(line,bAn,gut=true){const k=kralle(bAn);return gut&&k.fang?k.ziel:line;}
