// R96: Huegel am Horizont - vorher glatte Halbkugeln, jetzt gewellte Kuppen mit Farbverlauf und Motiv je Strecke.
// Reine Rechenfunktionen (ohne three), damit sie testbar bleiben. (x,y,z) ist immer die Richtung auf der Einheitskugel.
const TAU=Math.PI*2;
// Verformung 0.84..1: nie groesser als die alte Kugel, damit kein Huegel naeher an eine Strecke rueckt
export function hillFactor(x,y,z,seed=0){const a=Math.atan2(z,x),flat=Math.sqrt(Math.max(0,1-y*y));
 const w=(Math.sin(a*3+seed*1.7)*.5+Math.sin(a*5-seed*2.3+y*4)*.3+Math.sin(a*2+y*7+seed)*.2)*flat+Math.sin(y*6+seed*3.1)*.25*(1-flat);
 return .92+.08*Math.max(-1,Math.min(1,w));}
const mix=(a,b,t)=>a.map((v,i)=>v+(b[i]-v)*t),step=(e0,e1,x)=>{const t=Math.max(0,Math.min(1,(x-e0)/(e1-e0)));return t*t*(3-2*t);};
// base = lineare RGB-Grundfarbe; kind = Thema der Strecke
export function hillColor(base,kind,x,y,z,seed=0){const a=Math.atan2(z,x),h=Math.max(0,Math.min(1,y));
 if(kind==='choco'){const rim=.56+.075*Math.sin(a*6+seed)+.045*Math.sin(a*11-seed*2);          // Zuckerguss laeuft in Nasen herunter
  return mix(base.map(v=>v*(.7+.5*h)),[.95,.72,.6],step(rim-.03,rim+.03,h));}
 if(kind==='night'||kind==='haunted'||kind==='fortress')return mix(base.map(v=>v*1.9+.006),base,step(0,.55,h));    // Dunst am Fuss
 const band=Math.sin(h*24+Math.sin(a*3+seed)*1.4),k=.74+.42*h+.045*band;                         // Almwiese: unten satt, oben sonnig, Maehstreifen
 const c=[base[0]*k*(1+.45*h),base[1]*k,base[2]*k*(1-.3*h)];
 return kind==='beach'?mix([.78,.62,.36],c,step(.1,.26,h+.03*Math.sin(a*7+seed))):c;}
// Baumplaetze: Richtungen auf der Kuppe, auf der Seite zur Strecke hin (inward = Winkel zur Inselmitte), nie ganz oben
export function hillSpots(n,inward,rnd){const out=[];for(let i=0;i<n;i++){const a=inward+(rnd()-.5)*TAU*.62,y=.22+rnd()*.62,f=Math.sqrt(1-y*y);out.push([Math.cos(a)*f,y,Math.sin(a)*f]);}return out;}
// ---------- R97: Tafelberge (Sonnen-Canyon) und Vulkane (Lava-Feste) - vorher siebeneckige Zylinder
// Profil: Radius-Anteil bei Winkel a und Hoehe t (0 Fuss .. 1 Oberkante). Nie groesser als 1, der alte Fussradius bleibt die Grenze.
export function butteR(a,t,seed=0){const flute=.5+.5*Math.sin(a*9+seed*2.1+Math.sin(a*4+seed)*1.3),lobes=.5+.5*Math.sin(a*3+seed);
 const ledge=t<.3?1-.34*(t/.3)**.7:t<.34?.66-.03*((t-.3)/.04):t<.68?.63-.035*((t-.34)/.34):t<.72?.595-.05*((t-.68)/.04):.545-.02*((t-.72)/.28);   // Schuttfuss, zwei Stufen, Wand
 return ledge*(1-.12*lobes-.09*flute*(t<.3?.4:1));}
export function butteColor(base,cap,a,t,seed=0){const y=t*11+Math.sin(a*3+seed)*.35+Math.sin(a*7-seed)*.12,b=Math.sin(y*1.7)*.5+Math.sin(y*4.1+seed)*.3;
 const flute=Math.sin(a*9+seed*2.1+Math.sin(a*4+seed)*1.3),k=.82+.3*t+.16*b+.09*flute;const c=base.map(v=>v*k);return t>.965?cap:t>.3&&b>.52?mix(c,cap,.55):c;}
export function volcanoR(a,t,seed=0){const ridge=Math.sin(a*7+seed*1.3+t*2)*.5+Math.sin(a*13-seed)*.3;return Math.min(1,(.24+.76*(1-t)**1.75)*(.93+.07*ridge*(1-t*.6)));}
export function volcanoColor(base,a,t,seed=0){const ridge=Math.sin(a*7+seed*1.3+t*2),k=.72+.34*ridge*.5+.25*(1-t);return mix(base.map(v=>v*k),[.62,.14,.03],step(.82,1,t)*.8);}
// Lavastroeme: Winkel eines Stroms bei Hoehe t (schlaengelt sich hinab)
export const lavaAngle=(i,t,seed=0)=>i*2.2+seed*1.9+Math.sin(t*7+i*2+seed)*.16;
