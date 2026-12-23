// R116 Eisstock-See: Tiefschnee-Streifen. Wer hindurchfaehrt, schiebt einen Schneeball vor sich her, der waechst und dann davonrollt. Rein, ohne Three.
export const SB={zeit:1.05,min:.3,breit:2.9,rMin:.45,rMax:1.75,tempo:15,leben:2.4,abstand:2.6};
/** Fuellstand 0..1 nach dt Sekunden im Schnee (mit Mindesttempo, damit Stehen nichts bringt). */
export const schneeWachsen=(k,dt,v)=>v<9?k:Math.min(1,k+dt/SB.zeit*Math.min(1.25,v/28));
export const schneeRadius=k=>SB.rMin+(SB.rMax-SB.rMin)*Math.cbrt(Math.max(0,Math.min(1,k)));
export const imSchnee=(rel,span,off,mitte)=>rel>=0&&rel<=span&&Math.abs(off-mitte)<=SB.breit;
/** Was beim Verlassen passiert: null = zerfaellt, sonst Turbo-Dauer fuer den Schieber. */
export const schneeSchub=k=>k<SB.min?null:k>=1?1.5:.5+.7*k;
export const ballTrifft=(dd,doff,R)=>Math.abs(dd)<R+1&&Math.abs(doff)<R+.8;
