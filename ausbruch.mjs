// R134 Zwergenschmiede: der Vulkan spuckt Brocken auf die Strecke. Zeit in Schlaegen der Musik. Rein, ohne Three.
// Ablauf je Stelle: Warnkreis waechst, Brocken fliegt, Einschlag, dann glueht der Krater und gibt Schub, dann erkaltet er.
export const AUS={cyc:32,flug:.09,schlag:.26,hart:.022,heiss:.72,r:3.1,hoch:46};
export const ausU=(b,ph)=>{const u=((b-ph)/AUS.cyc)%1;return u<0?u+1:u;};
export const ausWarn=u=>u<AUS.schlag?Math.min(1,u/.06):0;                       // Warnkreis sichtbar
export const ausFlug=u=>u>=AUS.flug&&u<AUS.schlag?(u-AUS.flug)/(AUS.schlag-AUS.flug):-1;   // 0..1 im Flug, sonst -1
export const ausTrifft=u=>u>=AUS.schlag-.004&&u<AUS.schlag+AUS.hart;            // hier wird man umgehauen
export const ausHeiss=u=>u>=AUS.schlag+AUS.hart&&u<AUS.heiss;                   // gluehender Krater: Schub
export const ausGlut=u=>u<AUS.schlag?0:u<AUS.heiss?1-.3*(u-AUS.schlag)/(AUS.heiss-AUS.schlag):Math.max(0,.7*(1-(u-AUS.heiss)/.12));
export const ausAuf=(off,dd,r=AUS.r)=>Math.hypot(off,dd)<=r+.7;
// Flugbahn vom Krater zur Stelle: gleichmaessig waagrecht, Bogen nach oben
export function ausBahn(k,a,z,out={}){out.x=a.x+(z.x-a.x)*k;out.z=a.z+(z.z-a.z)*k;out.y=a.y+(z.y-a.y)*k+AUS.hoch*4*k*(1-k);return out;}
// Eruption des Berges: kurzer Schub bei jedem Abschuss (0..1)
export function ausSchub(b,phasen){let m=0;for(const p of phasen){const v=ausU(b,p)-AUS.flug;if(v>-.02&&v<.1)m=Math.max(m,v<0?1+v/.02:1-v/.1);}return m;}
