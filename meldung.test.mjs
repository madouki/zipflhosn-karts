import test from 'node:test';import assert from 'node:assert/strict';
import {neu,melde,takt,rang} from './meldung.mjs';
const lauf=(q,s,g)=>{const e=[];for(let t=0;t<s;t+=.05){const r=takt(q,.05,g);if(r)e.push(r);}return e;};
test('Vorrang: Missgeschick verdraengt Lob, Lob nie ein Missgeschick',()=>{assert.equal(rang('WINDSCHATTEN-TURBO!','good'),1);assert.equal(rang('GESCHMIEDET! 🔨','bad'),3);assert.equal(rang('KRAUTKOPF! ×3'),2);
 const q=neu();assert.equal(melde(q,'FUNKENSCHUB!',.6,'good'),'zeigen');assert.equal(melde(q,'GESCHMIEDET!',1.2,'bad'),'zeigen');assert.equal(melde(q,'SONNEN-TURBO!',.7,'good'),'weg');assert.equal(q.text,'GESCHMIEDET!');});
test('Kleinkram wiederholt sich nicht staendig',()=>{const q=neu();melde(q,'SONNEN-TURBO!',.7,'good');lauf(q,2);assert.equal(melde(q,'SONNEN-TURBO!',.7,'good'),'weg');lauf(q,5);assert.equal(melde(q,'SONNEN-TURBO!',.7,'good'),'zeigen');});
test('Normale Meldung wartet hinter einer Warnung und kommt danach',()=>{const q=neu();melde(q,'AUSGERUTSCHT!',1,'bad');assert.equal(melde(q,'RUNDE 1: 0:33',2,''),'warten');assert.deepEqual(lauf(q,1.3).filter(x=>x==='zeigen'),['zeigen']);assert.equal(q.text,'RUNDE 1: 0:33');});
test('Waehrend der Startkarte bleibt der Platz frei',()=>{const q=neu();assert.equal(melde(q,'👻 Dein Geist fährt mit',2,'',true),'warten');assert.deepEqual(lauf(q,1,true),[]);assert.deepEqual(lauf(q,.2),['zeigen']);});
