// R170 Riesenkuckuck (Kuckucksuhr-Flug): schiesst zur vollen Stunde aus der haushohen Uhr, pickt dreimal auf den Platz und faehrt wieder ein. Rein, ohne Three. b = Schlaege
export const KK={d:190,vor:-29,r:4.4,welle:8,takt:16,auf:1.6,raus:4.4,picks:[5.4,7.4,9.4],rein:10.8,zu:12.8,gasse:4.6,bpm:150};
const mod=(a,n)=>((a%n)+n)%n,glatt=k=>{k=Math.max(0,Math.min(1,k));return k*k*(3-2*k);};
/** aus 0..1 = Schere ausgefahren, tuer 0..1 = offen, kopf 0..1 = 1 am Boden, warn 0..1 */
export function stand(b){const u=mod(b,KK.takt);let aus=0;if(u>KK.raus&&u<KK.rein){const k=Math.min(1,(u-KK.raus)/.7);aus=1-(1-k)**3;}else if(u>=KK.rein)aus=1-glatt((u-KK.rein)/1.7);let kopf=0;for(const p of KK.picks){const v=u-p;if(v>-.55&&v<=0)kopf=Math.max(kopf,((v+.55)/.55)**2);else if(v>0&&v<1)kopf=Math.max(kopf,1-glatt((v-.12)/.8));}
 return {aus,kopf,tuer:glatt((u-KK.auf)/.8)*(1-glatt((u-KK.zu)/.8)),warn:u>KK.auf&&u<KK.picks[2]?Math.min(1,(u-KK.auf)*2):0};}
/** Nummer des Pickers, der gerade einschlaegt, sonst -1 */
export function pickt(b){const u=mod(b,KK.takt);return KK.picks.findIndex(p=>u>=p-.1&&u<p+.35);}
/** a = Meter laengs ab der Uhr (minus davor), o quer. 2 = Schnabel, 1 = nur die Stosswelle */
export function getroffen(a,o,b){if(pickt(b)<0)return 0;const l=Math.hypot(a-KK.vor,o);return l<KK.r?2:l<KK.welle?1:0;}
/** unterm ausgefahrenen Kuckuck hindurch */
export const drunter=(a,o,b)=>a>-20&&a<-6&&Math.abs(o)<KK.gasse&&stand(b).aus>.8;
/** Gegner: am Schnabel aussen vorbei, dann zur Mitte unter die Schere, wenn der Vogel noch draussen ist */
export function kuckuckSpur(line,a,b,v,id=0,gut=true){if(!gut||a<-85||a>-2)return line;const w=Math.max(12,v),f=KK.bpm/60,sd=(Math.abs(line)>1?line>0:id%2)?1:-1;if(a<KK.vor+5){let gefahr=false;for(let k=-10;k<=10;k+=2){const bb=b+(KK.vor+k-a)/w*f;for(const e of [-.5,0,.5])if(pickt(bb+e)>=0)gefahr=true;}return gefahr?sd*(KK.welle+1.6):Math.max(-3,Math.min(3,line));}return stand(b+(-13-a)/w*f).aus>.8?sd*1.5:Math.max(-5.5,Math.min(5.5,line));}
