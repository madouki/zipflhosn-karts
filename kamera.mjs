// R105: Schnittplan fuer Startaufstellung und Zieleinfahrt (Sekunden). Reine Rechnung, die Einstellungen selbst liegen in game.js.
export const INTRO=Object.freeze({kran:1.8,feld:5,held:6.4,total:7.6,kurz:2.6});
export const FIN=Object.freeze({linie:1.7,held:3.9,tafel:4.3});
export const ease=u=>{u=Math.max(0,Math.min(1,u));return u*u*(3-2*u);};
const cut=(t,list)=>{let a=0;for(const [k,b] of list){if(t<b)return {k,u:Math.max(0,(t-a)/(b-a))};a=b;}const [k]=list[list.length-1];return {k,u:1};};
export const introShot=t=>cut(t,[['kran',INTRO.kran],['feld',INTRO.feld],['held',INTRO.held],['schwenk',INTRO.total]]);
export const finShot=t=>cut(t,[['linie',FIN.linie],['jubel',FIN.held],['held',1e9]]);
// Zeitlupe an der Ziellinie, danach weich zurueck auf normales Tempo
export const slowmo=t=>t<.9?.38:t<1.7?.38+.62*ease((t-.9)/.8):1;
