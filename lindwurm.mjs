// R169 Lindwurm (Lava-Feste): reckt den Hals aus dem Lavasee ueber die Fahrbahn und speit abwechselnd links und rechts Feuer auf die Strasse. Danach glueht die Spur und gibt Turbo. Rein, ohne Three. b = Schlaege
export const LI={d:196,von:-46,bis:-10,innen:.6,aussen:8.6,mitte:4.6,seite:12,warn:3.2,feuer:3.6,heiss:4.6,bpm:178};
const mod=(a,n)=>((a%n)+n)%n;
/** s = Seite +1/-1; genau einer der Werte warn/feuer/heiss ist > 0 (0..1 = Fortschritt), sonst Ruhe */
export function phase(b){const s=mod(Math.floor(b/LI.seite),2)?-1:1,u=mod(b,LI.seite),z={s,warn:0,feuer:0,heiss:0};if(u<LI.warn)z.warn=Math.max(1e-6,u/LI.warn);else if(u<LI.warn+LI.feuer)z.feuer=Math.max(1e-6,(u-LI.warn)/LI.feuer);else if(u<LI.warn+LI.feuer+LI.heiss)z.heiss=Math.max(1e-6,(u-LI.warn-LI.feuer)/LI.heiss);return z;}
export const imStreifen=(a,o,s)=>a>=LI.von&&a<=LI.bis&&o*s>=LI.innen&&o*s<=LI.aussen;
export function lage(a,o,b){const z=phase(b);return !imStreifen(a,o,z.s)?0:z.feuer?-1:z.heiss?1:0;}
/** Gegner: suchen die Seite, auf der es waehrend der ganzen Durchfahrt nicht brennt, am liebsten die gluehende */
export function wurmSpur(line,a,b,v,gut=true){if(!gut||a<-95||a>LI.bis)return line;const w=Math.max(12,v),t0=Math.max(0,LI.von-2-a)/w,t1=(LI.bis-a)/w,f=LI.bpm/60;let best=line<0?-1:1,wert=-1e9;for(const s of [1,-1]){let q=line*s>0?.2:0;for(let t=t0;t<=t1+.01;t+=.1)for(const e of [-.25,.25]){const z=phase(b+(t+e)*f);if(z.s!==s)continue;if(z.feuer)q-=3;else if(z.heiss)q+=.12;}if(q>wert){wert=q;best=s;}}return best*LI.mitte;}
