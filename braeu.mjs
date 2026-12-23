// R112 Sternenbraeu (Bierstrasse): Zapfstrahl, der im Takt die Spur wechselt, und das Prost-Tor. Zeit in Schlaegen der Musik. Rein, ohne Three.
export const ZAPF={bpm:146,cyc:16,spur:4.3,breit:2.35,abstand:16,n:3};
const mod=(a,n)=>((a%n)+n)%n;
/** Querlage des Strahls: links - Mitte - rechts - Mitte, je 2,4 Schlaege stehen, dann 1,6 Schlaege gleiten. */
export function zapfX(b,ph=0){const u=mod(b+ph*4,ZAPF.cyc)/4,i=Math.floor(u),f=u-i,k=f<.6?0:(f-.6)/.4,e=k*k*(3-2*k),L=[-1,0,1,0];return ZAPF.spur*(L[i]+(L[(i+1)%4]-L[i])*e);}
export const zapfTrifft=(off,b,ph)=>Math.abs(off-zapfX(b,ph))<=ZAPF.breit;
/** Prost-Tor: Neigung der Kruege 0..1, Zusammenstoss alle 8 Schlaege bei u=0. */
export function prostKipp(b){const u=mod(b,8);if(u<.5)return 1-u*.5;if(u<2){const k=(u-.5)/1.5;return .75*(1-k*k*(3-2*k));}if(u<6.6)return 0;if(u<7.2)return -.28*(u-6.6)/.6;const k=(u-7.2)/.8;return -.28+1.28*k*k;}
export const prostJetzt=b=>{const u=mod(b,8);return u<.9||u>7.6;};
