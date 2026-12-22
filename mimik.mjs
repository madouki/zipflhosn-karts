// R97: Mimik und Gestik der Fahrer (Nutzerwunsch). Reine Logik ohne Three.js: Ereignisse rein, Zielhaltung raus, weich nachgefuehrt.
// Haltung (16 Zahlen): Kopf drehen/nicken/neigen, Augenhoehe | Arm links/rechts heben, nach aussen links/rechts | Braue schraeg/hoch, Mund auf, Mundwinkel
// | Kopf strecken (1 = normal, Breite gleicht aus), Augen herausspringen, Armlaenge, Huepfer (m)
export const POSE_N=16;
export const REST=Object.freeze([0,0,0,1, 0,0,0,0, 0,0,1,0, 1,1,1,0]);
export const PRIO=Object.freeze({hit:5,win:4,lose:4,threat:3,passed:2,happy:1});
export const DUR=Object.freeze({hit:1.9,passed:2,happy:1.8,threat:.5,win:1e9,lose:1e9});
export const newMood=(seed=0)=>({kind:'',t:0,left:0,side:1,seed,blink:1.5+seed%3,pose:REST.slice(),vel:REST.map(()=>0)});
// Neues Ereignis: Wichtigeres verdraengt Unwichtigeres, Gleiches verlaengert nur (kein Neustart der Bewegung)
export function setMood(m,kind,side=1,dur=DUR[kind]){if(!(kind in PRIO))return false;
 if(m.kind&&PRIO[m.kind]>PRIO[kind])return false;
 if(m.kind===kind){m.left=Math.max(m.left,dur);return false;}
 m.kind=kind;m.t=0;m.left=dur;m.side=side<0?-1:1;return true;}
export function moodTarget(m,steer=0){const t=m.t,s=m.side,w=Math.sin(t*15+m.seed),q=REST.slice();q[0]=steer*.38;q[2]=-steer*.08;
 const hop=(f,h)=>Math.abs(Math.sin(t*f))*h,big=t<.16;                       // big: erster Schreckmoment, alles reisst auf
 if(m.kind==='hit'){const f=Math.sin(t*24);q[0]=Math.sin(t*15)*.95;q[1]=-.3;q[2]=f*.5;q[3]=1.35;q[4]=1.05+f*.22;q[5]=1.05-f*.22;q[6]=.9+f*.5;q[7]=.9-f*.5;q[8]=-.95;q[9]=2.2;q[10]=2.7;q[11]=-.6;q[12]=big?1.4:1.16+Math.sin(t*17)*.14;q[13]=big?1.75:1.45+Math.sin(t*19)*.12;q[14]=1.4;q[15]=hop(11,.3);}
 else if(m.kind==='threat'){q[0]=s*2.3;q[1]=-.05+w*.06;q[2]=w*.13;q[3]=1.3;q[s>0?5:4]=1.05;q[s>0?7:6]=.8+w*.5;q[8]=-1;q[9]=2.1;q[10]=2.3;q[11]=-1;q[12]=big?1.35:1.14+w*.05;q[13]=big?1.7:1.45;q[14]=1.35;q[15]=.12+hop(14,.1);}
 else if(m.kind==='passed'){const p=Math.sin(t*20);q[0]=s*1.3;q[1]=.08+p*.12;q[2]=p*.1;q[3]=.6;q[s>0?5:4]=1.02+p*.34;q[s>0?7:6]=.5+p*.2;q[8]=1.35;q[9]=-1.1;q[10]=2+p*.35;q[11]=-1.5;q[12]=.84+p*.05;q[13]=1.3;q[14]=1.4;q[15]=hop(10,.1);}
 else if(m.kind==='happy'){const g=Math.sin(t*10);q[0]=-s*.75+g*.12;q[1]=-.12;q[2]=g*.3;q[3]=.62;q[s>0?5:4]=1.15;q[s>0?7:6]=.75+w*.5;q[8]=-.3;q[9]=1.7;q[10]=2.1;q[11]=1.4;q[12]=1.1+Math.sin(t*20)*.1;q[13]=1.25;q[14]=1.45;q[15]=hop(10,.2);}
 else if(m.kind==='win'){const b=Math.sin(t*7+m.seed);q[0]=Math.sin(t*1.7+m.seed)*.7;q[1]=-.28+b*.14;q[2]=b*.32;q[3]=.6;q[4]=1.12+b*.26;q[5]=1.12-b*.26;q[6]=q[7]=.85+Math.sin(t*14)*.35;q[8]=-.35;q[9]=1.9;q[10]=2.4;q[11]=1.6;q[12]=1.1+Math.sin(t*14)*.13;q[13]=1.3;q[14]=1.5;q[15]=hop(7,.38);}
 else if(m.kind==='lose'){const z=Math.sin(t*9);q[0]=Math.sin(t*2.6)*.5;q[1]=.52+z*.05;q[2]=.16+z*.05;q[3]=.62;q[4]=q[5]=-.16;q[8]=-1.45;q[9]=.7;q[10]=1.35+Math.max(0,z)*.6;q[11]=-2;q[12]=.8+z*.035;q[13]=1.35;q[15]=-.06;}
 return q;}
export function stepMood(m,dt,steer=0){m.t+=dt;if(m.kind){m.left-=dt;if(m.left<=0){m.kind='';m.t=0;}}
 // Gedaempfte Feder statt Ueberblendung: schiesst ueber das Ziel hinaus und federt nach (Zeichentrick)
 const q=moodTarget(m,steer),n=Math.max(1,Math.ceil(dt*120)),h=Math.min(dt,.25)/n,W=m.kind==='hit'?30:m.kind?23:14,Z=m.kind==='lose'?.8:m.kind?.46:.75;
 for(let c=0;c<n;c++)for(let i=0;i<POSE_N;i++){m.vel[i]+=((q[i]-m.pose[i])*W*W-2*Z*W*m.vel[i])*h;m.pose[i]+=m.vel[i]*h;}
 m.blink-=dt;if(m.blink<=0){if(m.blink<-.13)m.blink=2.2+((m.seed*7.3+m.t*3.1)%2.6);else if(m.kind!=='hit'&&m.kind!=='threat'){m.pose[3]=.08;m.vel[3]=0;}}
 return m.pose;}
// Platzwechsel erkennen: order = Fahrer-Ids nach Platz, near(a,b) = nah genug fuer eine Reaktion. Liefert [wer, 'passed'|'happy', gegen wen]
export function placeEvents(prev,order,near){const out=[];if(!prev||prev.length!==order.length)return out;const old=new Map(prev.map((id,i)=>[id,i]));
 for(let i=0;i<order.length;i++)for(let j=i+1;j<order.length;j++){const a=order[i],b=order[j];if(old.get(a)>old.get(b)&&near(a,b))out.push([b,'passed',a],[a,'happy',b]);}
 return out;}
