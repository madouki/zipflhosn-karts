// R109 Zwergenschmiede (Strecke 5): Rechnung fuer die Fallhaemmer. Zeit in Schlaegen der Musik (178 je Minute). Rein, ohne Three.
export const HAM={bpm:178,cyc:8,off:4.6,arm:6,half:2.1,rise:1.0,down:.15,hot:.56,gross:4.2,offG:4.7,weit:18};
export const hamU=(b,ph)=>{const u=((b-ph)/HAM.cyc)%1;return u<0?u+1:u;};
// Hub 0 = liegt auf dem Amboss, 1 = oben. Schlag bei u=0, kurz liegen, flott hoch, warten, fallen
export function hamLift(u){if(u<.09)return 0;if(u<.27){const k=(u-.09)/.18;return k*k*(3-2*k);}if(u<.92)return 1;const k=(u-.92)/.08;return 1-k*k;}
export const hamHits=u=>u>.965||u<HAM.down;             // hier wird man geplaettet
export const hamHot=u=>u>=HAM.down&&u<HAM.hot;           // gluehende Platte: Funkenschub
export const hamGlow=u=>u<HAM.hot?1-.45*u/HAM.hot:Math.max(0,.55*(1-(u-HAM.hot)/.16));
export const hamWarn=u=>u>.74&&u<.92?(u-.74)/.18:0;      // Zittern vor dem Fall
export const hamOn=(off,g=1)=>Math.abs(off)<=(g>1?4.2:HAM.half)+1.1;
