// R100 Almdorf (Strecke 1): reine Rechnung fuer Bergpanorama und Festwagen - ohne Three.js, damit testbar.
const TAU=Math.PI*2,sm=(a,b,x)=>{const t=Math.min(1,Math.max(0,(x-a)/(b-a)));return t*t*(3-2*t);};
const h2=(x,y)=>{const s=Math.sin(x*127.1+y*311.7)*43758.5453;return s-Math.floor(s);};
const n2=(x,y)=>{const i=Math.floor(x),j=Math.floor(y),u=sm(0,1,x-i),v=sm(0,1,y-j);return (h2(i,j)*(1-u)+h2(i+1,j)*u)*(1-v)+(h2(i,j+1)*(1-u)+h2(i+1,j+1)*u)*v;};
export const ALM_R0=196,ALM_R1=690;
// Hoehe ueber dem Talboden: Wiesenhaenge ab dem Talrand, dahinter Bergruecken mit scharfem Grat
export function almHeight(x,z){const r=Math.hypot(x,z);if(r<=ALM_R0)return -1.2;
 const meadow=(5+22*n2(x*.012+3,z*.012+9)+5*n2(x*.04,z*.04))*sm(ALM_R0,300,r);
 let ridge=0,amp=1,fr=.0062,sum=0;for(let o=0;o<4;o++){const q=1-Math.abs(n2(x*fr+o*17.3,z*fr+o*5.1)*2-1);ridge+=q*q*amp;sum+=amp;amp*=.48;fr*=2.1;}
 const up=sm(285,520,r),down=1-.45*sm(560,ALM_R1,r);return -1.2+meadow+up*down*(26+178*Math.pow(ridge/sum,1.25));}
// Farbe nach Hoehe und Steilheit: Wiese, Bergwald, Fels, Schnee (lineare RGB-Anteile)
export function almColor(h,steep,x,z){const j=n2(x*.03+40,z*.03)*14-7,mix=(a,b,t)=>a.map((v,i)=>v+(b[i]-v)*t);
 const patch=n2(x*.02,z*.02+80);let c=mix([.115,.36,.055],[.25,.47,.075],patch);
 c=mix(c,[.028,.125,.05],sm(24,44,h+j));c=mix(c,[.30,.31,.34],sm(62,86,h+j*1.4)*(.55+.45*sm(.25,.7,steep)));
 return mix(c,[.90,.94,1.0],sm(104,128,h+j*1.6)*(1-.55*sm(.95,1.7,steep)));}
// Festwagen: faehrt den Abschnitt ab, bleibt am Ende kurz weg und kommt am Anfang wieder. k = Groesse 0..1 fuer weiches Ein/Aus
export function wagonAt(t,len,v,pause=3){const T=len/v,c=((t%(T+pause))+T+pause)%(T+pause);if(c>=T)return {x:0,k:0,on:false};const k=Math.min(1,c/.8,(T-c)/.8);return {x:c*v,k,on:k>.6};}

// R101 Goldrausch-Canyon (Strecke 2): Duenen am Talrand, dahinter Tafelberge in Stufen mit Gesteinsbaendern
export function mesaHeight(x,z){const r=Math.hypot(x,z);if(r<=ALM_R0)return -1.2;
 const dune=(2+7*n2(x*.018+5,z*.018+2)+3*Math.abs(Math.sin(x*.05+z*.03+n2(x*.01,z*.01)*5)))*sm(ALM_R0,255,r);
 const m=n2(x*.0105+11,z*.0105+4)*.72+n2(x*.031+2,z*.031+7)*.28,far=sm(235,330,r);let h=0;
 for(const [t,top] of [[.40,20],[.50,30],[.585,34],[.68,28]])h+=top*sm(t,t+.022,m)*far;
 return -1.2+dune+h*(.75+.5*n2(x*.004,z*.004))+far*3*n2(x*.09,z*.09);}
export function mesaColor(h,steep,x,z){const mix=(a,b,t)=>a.map((v,i)=>v+(b[i]-v)*t),w=n2(x*.05,z*.05)*3,k=(h+w)*.16,band=.5+.5*Math.sin(k*2.1)*Math.cos(k*.83+1);
 let c=mix([.78,.40,.15],[.88,.52,.24],n2(x*.02,z*.02+30));const rock=mix(mix([.50,.13,.05],[.80,.32,.12],band),[.93,.62,.36],sm(.86,.98,band));
 c=mix(c,rock,sm(.45,1.0,steep));return mix(c,[.34,.36,.12],(1-sm(.2,.5,steep))*sm(16,26,h)*.35);}
// Geysir: ruhig, Vorwarnung mit Dampf, Ausbruch. k = Staerke 0..1
export const GEYSIR={rest:3.4,warn:.9,erupt:1.5};
export function geysirAt(t,ph=0){const T=GEYSIR.rest+GEYSIR.warn+GEYSIR.erupt,c=(((t+ph)%T)+T)%T;if(c<GEYSIR.rest)return {s:'rest',k:0};if(c<GEYSIR.rest+GEYSIR.warn)return {s:'warn',k:(c-GEYSIR.rest)/GEYSIR.warn};
 const u=(c-GEYSIR.rest-GEYSIR.warn)/GEYSIR.erupt;return {s:'erupt',k:Math.min(1,u*7,(1-u)*4)};}
