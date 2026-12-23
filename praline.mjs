// R117 Schoko-Matsch: Rezept in zwei Schritten. Schokovorhang gibt eine Glasur, der Streuselstreifen macht daraus eine Praline (Turbo). Zeit in Schlaegen (Swing, 146). Rein, ohne Three.
export const PR={bpm:146,cyc:16,mitte:5.2,breit:4.6,hoch:8.6,streuBreit:3.1,haelt:22};
const mod=(a,n)=>((a%n)+n)%n,glatt=k=>{k=Math.max(0,Math.min(1,k));return k*k*(3-2*k);};
/** Staerke des Vorhangs je Seite (-1/+1): acht Schlaege links, acht rechts; kurz ueberlappend, damit immer irgendwo Schokolade laeuft. */
export function vorhang(b,seite,ph=0){const u=mod(b+(seite>0?PR.cyc/2:0)+ph*PR.cyc/4,PR.cyc);return u<8?glatt(u/.9):1-glatt((u-8)/.9);}
export const imVorhang=(off,seite)=>Math.abs(off-seite*PR.mitte)<=PR.breit;
export const imStreusel=(rel,span,off,mitte)=>rel>=0&&rel<=span&&Math.abs(off-mitte)<=PR.streuBreit;
/** Ergebnis am Streuselstreifen: mit Glasur die Praline, ohne nur ein kleiner Schubs. */
export const rezept=glasur=>glasur?{turbo:1.8,praline:true}:{turbo:.35,praline:false};
