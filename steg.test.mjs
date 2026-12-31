import test from 'node:test';import assert from 'node:assert/strict';import {STEG,stegHoehe,stegWand,stegLinie} from './steg.mjs';
const s={len:58,side:1,zu:true};
test('Steg: Auffahrt steigt stetig, daneben und dahinter Strasse',()=>{assert.equal(stegHoehe(s,-1,0),0);assert.equal(stegHoehe(s,59,0),0);assert.equal(stegHoehe(s,30,2),0);assert.equal(stegHoehe(s,30,0),STEG.hoch);let a=0;for(let x=0;x<=STEG.auf;x+=.5){const h=stegHoehe(s,x,0);assert.ok(h>=a&&h-a<.1);a=h;}});
test('Steg: Wand schiebt nur, wer unten ist, und immer zur Strasse',()=>{assert.equal(stegWand(s,30,0,STEG.hoch),null);assert.equal(stegWand(s,1,0,0),null);assert.ok(stegWand(s,30,-1,0)<-STEG.halb);assert.ok(stegWand(s,30,1.2,0)<0);assert.equal(stegWand(s,30,-3,0),null);});
test('Steg: Computer-Fahrer bleiben auf der freien Seite',()=>{assert.equal(stegLinie(s,10,6),STEG.frei);assert.equal(stegLinie(s,10,-6),-6);assert.equal(stegLinie(s,-60,6),6);assert.equal(stegLinie({...s,side:-1},10,-6),-STEG.frei);});
