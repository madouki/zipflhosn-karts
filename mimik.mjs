// R97: Mimik und Gestik der Fahrer (Nutzerwunsch). Reine Logik ohne Three.js: Ereignisse rein, Zielhaltung raus, weich nachgefuehrt.
// Haltung (12 Zahlen): Kopf drehen/nicken/neigen, Augenhoehe | Arm links/rechts heben, nach aussen links/rechts | Braue schraeg/hoch, Mund auf, Mundwinkel
export const POSE_N=12;
export const REST=Object.freeze([0,0,0,1, 0,0,0,0, 0,0,1,0]);
export const PRIO=Object.freeze({hit:5,win:4,lose:4,threat:3,passed:2,happy:1});
export const DUR=Object.freeze({hit:1.5,passed:1.5,happy:1.3,threat:.35,win:1e9,lose:1e9});
export const newMood=(seed=0)=>({kind:'',t:0,left:0,side:1,seed,blink:1.5+seed%3,pose:REST.slice()});
// Neues Ereignis: Wichtigeres verdraengt Unwichtigeres, Gleiches verlaengert nur (kein Neustart der Bewegung)
export function setMood(m,kind,side=1,dur=DUR[kind]){if(!(kind in PRIO))return false;
 if(m.kind&&PRIO[m.kind]>PRIO[kind])return false;
 if(m.kind===kind){m.left=Math.max(m.left,dur);return false;}
 m.kind=kind;m.t=0;m.left=dur;m.side=side<0?-1:1;return true;}
export function moodTarget(m,steer=0){const t=m.t,s=m.side,w=Math.sin(t*15+m.seed),q=REST.slice();q[0]=steer*.38;q[2]=-steer*.08;
 if(m.kind==='hit'){const f=Math.sin(t*22);q[0]=Math.sin(t*13)*.5;q[1]=-.22;q[2]=f*.3;q[3]=1.28;q[4]=.95+f*.12;q[5]=.95-f*.12;q[6]=q[7]=.75+f*.3;q[8]=-.55;q[9]=1;q[10]=1.75;q[11]=-.5;}
 else if(m.kind==='threat'){q[0]=s*2.25;q[1]=.05;q[2]=w*.06;q[3]=1.25;q[s>0?5:4]=.8;q[s>0?7:6]=.6+w*.35;q[8]=-.6;q[9]=1;q[10]=1.45;q[11]=-.7;}
 else if(m.kind==='passed'){q[0]=s*1.05;q[1]=-.05;q[2]=w*.05;q[3]=.72;q[s>0?5:4]=.82+w*.16;q[s>0?7:6]=.55;q[8]=.75;q[9]=-.5;q[10]=1.25;q[11]=-1;}
 else if(m.kind==='happy'){q[0]=-s*.5+steer*.2;q[2]=Math.sin(t*9)*.12;q[3]=.86;q[s>0?5:4]=1;q[s>0?7:6]=.62+w*.25;q[8]=-.15;q[9]=.7;q[10]=1.45;q[11]=.8;}
 else if(m.kind==='win'){const b=Math.sin(t*7+m.seed);q[0]=Math.sin(t*1.7+m.seed)*.6;q[1]=-.16+b*.08;q[2]=b*.14;q[3]=.82;q[4]=1+b*.1;q[5]=1-b*.1;q[6]=q[7]=.72+Math.sin(t*14)*.16;q[8]=-.2;q[9]=.8;q[10]=1.6;q[11]=1;}
 else if(m.kind==='lose'){q[0]=Math.sin(t*2.6)*.35;q[1]=.42+Math.sin(t*1.3)*.05;q[2]=.1;q[3]=.62;q[8]=-.85;q[9]=.25;q[10]=.6;q[11]=-1.2;}
 return q;}
export function stepMood(m,dt,steer=0){m.t+=dt;if(m.kind){m.left-=dt;if(m.left<=0){m.kind='';m.t=0;}}
 const q=moodTarget(m,steer),k=1-Math.exp(-dt*(m.kind==='hit'?20:11));for(let i=0;i<POSE_N;i++)m.pose[i]+=(q[i]-m.pose[i])*k;
 m.blink-=dt;if(m.blink<=0){if(m.blink<-.13)m.blink=2.2+((m.seed*7.3+m.t*3.1)%2.6);else if(m.kind!=='hit'&&m.kind!=='threat')m.pose[3]=.08;}
 return m.pose;}
// Platzwechsel erkennen: order = Fahrer-Ids nach Platz, near(a,b) = nah genug fuer eine Reaktion. Liefert [wer, 'passed'|'happy', gegen wen]
export function placeEvents(prev,order,near){const out=[];if(!prev||prev.length!==order.length)return out;const old=new Map(prev.map((id,i)=>[id,i]));
 for(let i=0;i<order.length;i++)for(let j=i+1;j<order.length;j++){const a=order[i],b=order[j];if(old.get(a)>old.get(b)&&near(a,b))out.push([b,'passed',a],[a,'happy',b]);}
 return out;}
