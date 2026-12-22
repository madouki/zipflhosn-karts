import test from 'node:test';import assert from 'node:assert/strict';
import {newMood,setMood,stepMood,moodTarget,placeEvents,REST,POSE_N,PRIO} from './mimik.mjs';
const run=(m,s,st=0)=>{for(let i=0;i<s*60;i++)stepMood(m,1/60,st);return m.pose;};
test('ein Treffer verdraengt das Ueberholt-Werden, nicht umgekehrt',()=>{const m=newMood(1);setMood(m,'passed',-1);assert.ok(setMood(m,'hit'));assert.equal(setMood(m,'passed'),false);assert.equal(m.kind,'hit');});
test('Gefahr von hinten: Kopf dreht nach hinten, Augen gross, ein Arm oben',()=>{const m=newMood(1);setMood(m,'threat',-1);for(let i=0;i<40;i++){setMood(m,'threat',-1);stepMood(m,1/60);}assert.ok(m.pose[0]<-1.8);assert.ok(m.pose[3]>1.1);assert.ok(m.pose[4]>.6&&m.pose[5]<.1);});
test('nach dem Ereignis kehrt die Haltung zur Ruhe zurueck',()=>{const m=newMood(2);setMood(m,'hit');run(m,1.5);const p=run(m,1);for(let i=0;i<POSE_N;i++)if(i!==3)assert.ok(Math.abs(p[i]-REST[i])<.03,'Wert '+i);});
test('Sieger reckt beide Arme und lacht, Verlierer laesst den Kopf haengen',()=>{const w=newMood(0),l=newMood(0);setMood(w,'win');setMood(l,'lose');run(w,1);run(l,1);assert.ok(w.pose[4]>.8&&w.pose[5]>.8&&w.pose[11]>.8);assert.ok(l.pose[1]>.3&&l.pose[11]<-1&&l.pose[4]<.05);});
test('alle Haltungen bleiben endlich und in Grenzen',()=>{for(const k of Object.keys(PRIO))for(let t=0;t<6;t+=.05){const m=newMood(3);setMood(m,k);m.t=t;const q=moodTarget(m,1);assert.equal(q.length,POSE_N);for(const v of q)assert.ok(Number.isFinite(v)&&Math.abs(v)<2.7);}});
test('Platzwechsel meldet beide Beteiligten, nur wenn sie nah sind',()=>{assert.deepEqual(placeEvents([0,1,2],[1,0,2],()=>true),[[0,'passed',1],[1,'happy',0]]);assert.deepEqual(placeEvents([0,1,2],[1,0,2],()=>false),[]);assert.deepEqual(placeEvents(null,[0,1],()=>true),[]);});
