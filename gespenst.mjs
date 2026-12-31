// R171 Riesengespenst (Geisterhaus): schwebt ueber der Strasse und sperrt das Maul auf. Wer hineinfaehrt, wird selber fuer ein paar Sekunden zum Geist. Rein, ohne Three. b = Schlaege
export const GE={d:166,maul:6.4,breit:13,tief:12,weg:4.2,takt:16,bpm:140,dauer:7};
/** Mitte des Mauls quer zur Bahn */
export const maulX=b=>GE.weg*Math.sin(b/GE.takt*Math.PI*2);
/** a = Meter laengs, o quer. 2 = mitten ins Maul, 1 = nur ans Leintuch, 0 = vorbei */
export function verschluckt(a,o,b){if(Math.abs(a)>GE.tief)return 0;const l=Math.abs(o-maulX(b));return l<GE.maul?2:l<GE.breit?1:0;}
/** Deckkraft der Geisterhuelle: am Ende flackert sie */
export const huelle=rest=>rest<=0?0:rest<1.6?.5+.5*Math.sin(rest*18):Math.min(1,(GE.dauer-rest)*4+.2);
export function geistSpur(line,a,b,v,gut=true){if(!gut||a<-70||a>-GE.tief+2)return line;const t=(-GE.tief-a)/Math.max(10,v)*GE.bpm/60;return Math.max(-7,Math.min(7,maulX(b+Math.max(0,t))));}
