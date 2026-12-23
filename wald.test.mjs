import test from 'node:test';import assert from 'node:assert/strict';import {TAKT,taktLane,taktOff,taktLit,taktHit,taktTone} from './wald.mjs';
test('Taktpfad bleibt auf der Strasse und springt nie mehr als eine Spur',()=>{for(let s=0;s<9;s++)for(let r=0;r<40;r++){const a=taktLane(r,s);assert.ok(a>=0&&a<TAKT.lanes);assert.ok(Math.abs(a-taktLane(r+1,s))<=1);assert.ok(Math.abs(taktOff(a))<7);}});
test('wer dem Pfad folgt, trifft jede Reihe, wer geradeaus faehrt nicht',()=>{for(let s=0;s<5;s++){let hit=0;for(let r=0;r<16;r++){assert.ok(taktHit(r,taktOff(taktLane(r,s)),s)>=0);if(taktHit(r,0,s)>=0)hit++;}assert.ok(hit/16<TAKT.need,'geradeaus '+hit);}});
test('jede Reihe hat ein bis zwei helle Platten',()=>{for(let r=0;r<30;r++){let n=0;for(let l=0;l<TAKT.lanes;l++)n+=taktLit(r,l,3);assert.ok(n>=1&&n<=2);}});
test('Toene steigen',()=>{for(let n=0;n<10;n++)assert.ok(taktTone(n+1)>taktTone(n));});
