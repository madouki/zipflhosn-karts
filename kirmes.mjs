// R114 Magnet-Kirmes: "Hau den Lukas" (Absprung nach Takt) und Wechselmagnete. Zeit in Schlaegen der Musik (Walzer, 180). Rein, ohne Three.
export const KM={bpm:180,takt:6,pol:12,spur:4.6,reich:24,breit:3.1};
const mod=(a,n)=>((a%n)+n)%n,glatt=k=>{k=Math.max(0,Math.min(1,k));return k*k*(3-2*k);};
/** Hoehe des Lukas-Zeigers 0..1: steigt 3,4 Schlaege, steht 2 Schlaege an der Glocke, faellt. */
export function lukasHoehe(b){const u=mod(b,KM.takt);if(u<3.4)return .06+.94*Math.pow(u/3.4,1.5);if(u<5.4)return 1;return 1-.94*glatt((u-5.4)/.6);}
export const lukasVoll=b=>{const u=mod(b,KM.takt);return u>=3.1&&u<5.5;};
/** Absprung-Tempo nach oben: Volltreffer oder kleiner Hopser. */
export const lukasSprung=b=>lukasVoll(b)?15.8:7.4;
/** Staerke eines Magneten 0..1. ph 0/1: gegengleich, damit immer genau eine Seite zieht. */
export function magnetKraft(b,ph=0){const u=mod(b+ph*KM.pol/2,KM.pol);return u<.8?glatt(u/.8):u<5.4?1:u<6?1-glatt((u-5.4)/.6):0;}
/** Seitlicher Zug (m/s^2) zur Magnetspur; laesst kurz vor der Spur los, damit niemand darueber hinausgezogen wird. */
export function magnetZug(off,ziel,kraft,ab){const q=ziel-off,a=Math.abs(ab);if(a>=KM.reich)return 0;return Math.max(-1,Math.min(1,q/2.4))*46*kraft*(1-a/KM.reich*.6);}
