// Jetski: Verwandlung auf dem Wasser. Rumpfform und Wellen, rein gerechnet, ohne Three.
/** Rumpfquerschnitte [z, Kiel, Bordkante, halbe Breite]; Einheiten wie die Karts (vorn = +z). */
export const RUMPF=[[-2.35,.02,.58,.86],[-1.8,-.22,.62,1.02],[-.2,-.3,.66,1.06],[1.1,-.14,.78,.94],[1.95,.2,.94,.56],[2.55,.72,1.04,.12]];
export const DECK=[[-2.25,.54,.74,.8],[-1.6,.58,.84,.94],[-.1,.62,.9,.94],[.75,.66,1.32,.82],[1.55,.8,1.36,.58],[2.4,.95,1.1,.14]];
export const SITZ=[[-1.95,.72,1.04,.3],[-1.3,.74,1.18,.4],[-.2,.76,1.14,.38],[.45,.78,1.06,.24]];
const PROFIL=[[0,0],[.55,.12],[.92,.42],[1,.78],[.97,1],[0,1.05]];
/** Glatte Schale aus Querschnitten: {pos, idx}. n = Unterteilungen laengs. */
export function schale(st,n=20){const pos=[],idx=[],m=st.length-1,ring=[];for(const [a,b] of PROFIL)ring.push([a,b]);for(let i=PROFIL.length-2;i>0;i--)ring.push([-PROFIL[i][0],PROFIL[i][1]]);const W=ring.length;
 for(let i=0;i<=n;i++){const u=i/n*m,k=Math.min(m-1,Math.floor(u)),t=u-k,q=t*t*(3-2*t),s=st[k].map((v,j)=>v+(st[k+1][j]-v)*(j?q:t));for(const [a,b] of ring)pos.push(a*s[3],s[1]+(s[2]-s[1])*b,s[0]);}
 for(let i=0;i<n;i++)for(let j=0;j<W;j++){const a=i*W+j,b=i*W+(j+1)%W;idx.push(a,b,a+W,b,b+W,a+W);}
 for(const [i,f] of [[0,1],[n,0]]){const s=st[i?m:0],c=pos.length/3;pos.push(0,(s[1]+s[2])/2,s[0]);for(let j=0;j<W;j++){const a=i*W+j,b=i*W+(j+1)%W;f?idx.push(c,b,a):idx.push(c,a,b);}}
 return {pos,idx};}
/** Wellen zum Abspringen auf einer Bootsstrecke von x0 bis x1: alle 34 m eine, mit Abstand zu den Ufern. */
export const WELLE={abstand:34,rand:24,breite:15,hoch:1.15,min:12};
export function wellen(x0,x1){const a=x0+WELLE.rand,L=x1-WELLE.rand-a;if(L<0)return [];const n=Math.min(6,Math.floor(L/WELLE.abstand)+1),s=(L-(n-1)*WELLE.abstand)/2;return Array.from({length:n},(_,i)=>a+s+i*WELLE.abstand);}
/** Absprung: so hoch, dass Zeit fuer einen Trick bleibt, aber die naechste Welle nicht ueberflogen wird. */
export const wellenSprung=(v,g)=>Math.max(5,Math.min(8.6,g*WELLE.abstand*.72/Math.max(WELLE.min,v)/2));
/** Schraeglage in der Kurve und Bug hoch beim Beschleunigen. */
export const lage=(lenk,v)=>({z:-lenk*.42*Math.min(1,Math.abs(v)/18),x:-.05-.1*Math.min(1,Math.abs(v)/30)});
