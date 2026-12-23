// R110 Meldungszentrale: ein Platz, eine Meldung. Rein, ohne DOM.
// Vorrang: 1 Kleinkram (Turbo-Lob), 2 normal, 3 Missgeschick/Warnung
const KLEIN=/TURBO!?$|BOOST!?$|FUNKENSCHUB|AIRTIME|MÜNZE|TRICK|SAUBER!$|KLATSCH/i;
export const rang=(text,cls='')=>/\bbad\b/.test(cls)?3:/\bmt-|^🪞/.test(cls)||KLEIN.test(text)&&text.length<24?1:2;
export function neu(){return {text:'',cls:'',r:0,t:0,seit:9,next:null,zuletzt:new Map(),uhr:0};}
// zeigt an ('zeigen'), merkt vor ('warten') oder laesst weg ('weg')
export function melde(q,text,dauer=1.4,cls='',gesperrt=false){const r=rang(text,cls),vor=q.zuletzt.get(text);
 if(r===1&&(gesperrt||vor!==undefined&&q.uhr-vor<6))return 'weg';
 if(gesperrt||q.t>.25&&r<q.r||q.t>.25&&r===q.r&&q.seit<.7){if(r===1)return 'weg';if(!q.next||r>=q.next.r)q.next={text,dauer,cls,r,bis:q.uhr+(gesperrt?6:2.6)};return 'warten';}
 Object.assign(q,{text,cls,r,t:Math.max(.9,dauer),seit:0});q.zuletzt.set(text,q.uhr);if(q.zuletzt.size>40)q.zuletzt.delete(q.zuletzt.keys().next().value);return 'zeigen';}
// je Bild: 'ende' (ausblenden), 'zeigen' (vorgemerkte Meldung ist dran) oder ''
export function takt(q,dt,gesperrt=false){q.uhr+=dt;q.seit+=dt;let e='';if(q.t>0){q.t-=dt;if(q.t<=0){q.r=0;e='ende';}}
 if(q.next&&q.t<=0&&!gesperrt){const n=q.next;q.next=null;if(n.bis>=q.uhr){Object.assign(q,{text:n.text,cls:n.cls,r:n.r,t:Math.max(.9,n.dauer),seit:0});q.zuletzt.set(n.text,q.uhr);e='zeigen';}}return e;}
