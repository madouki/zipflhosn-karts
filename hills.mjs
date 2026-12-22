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
