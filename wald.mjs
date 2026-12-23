// R104 Leuchtwald (Strecke 3): Rechnung fuer Taktplatten - ein leuchtender Pfad schlaengelt sich ueber fuenf Spuren.
export const TAKT={lanes:5,laneW:3.1,rowL:6,need:.7};
const TON=[0,2,4,7,9,12,14,16,19,21,24]; // Dur-Pentatonik in Halbtoenen
// Spur des Pfads je Reihe: weiche Kurve, hoechstens eine Spur Versatz von Reihe zu Reihe; jede Runde ein anderer Pfad
export function taktLane(row,seed){return Math.max(0,Math.min(TAKT.lanes-1,Math.round(2+2.2*Math.sin(row*.3+seed*2.1))));}
export const taktOff=lane=>(lane-(TAKT.lanes-1)/2)*TAKT.laneW;
// Beide Nachbarn leuchten mit, wenn der Pfad dort die Spur wechselt - so bleibt er ohne Luecke fahrbar
export function taktLit(row,lane,seed){return lane===taktLane(row,seed)||lane===taktLane(row+1,seed)&&Math.abs(lane-taktLane(row,seed))===1;}
export const taktHit=(row,off,seed)=>{for(let l=0;l<TAKT.lanes;l++)if(taktLit(row,l,seed)&&Math.abs(off-taktOff(l))<TAKT.laneW*.62)return l;return -1;};
export const taktTone=n=>523.25*Math.pow(2,TON[Math.min(n,TON.length-1)]/12);
