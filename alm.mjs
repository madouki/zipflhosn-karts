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
