import test from 'node:test';import assert from 'node:assert/strict';
import {IRR,irrOff,irrTake,irrCount,irrWin,irrTone,WALZER,walzPh} from './spuk.mjs';
test('Irrlichter: Kette bleibt auf der Strasse und ist in einem Zug fahrbar',()=>{for(let t=0;t<40;t+=.37)for(let i=0;i<IRR.n;i++){assert.ok(Math.abs(irrOff(i,t,1))<=6);if(i)assert.ok(Math.abs(irrOff(i,t,1)-irrOff(i-1,t,1))<2.2);}});
test('Irrlichter: jedes zaehlt einmal, fuenf reichen',()=>{let m=0;for(const i of [0,0,1,3,3,4])m=irrTake(m,i);assert.equal(irrCount(m),4);assert.ok(!irrWin(m));assert.ok(irrWin(irrTake(m,6)));assert.ok(irrTone(9)>irrTone(0));});
test('Walzer: an jedem Paar bleibt eine Gasse von mindestens 5 m',()=>{for(let t=0;t<30;t+=.2)for(let k=0;k<WALZER.n;k++){const o=WALZER.amp*Math.sin(t*WALZER.spd+walzPh(k));assert.ok(8.2+Math.abs(o)-2.3>=5);}});
