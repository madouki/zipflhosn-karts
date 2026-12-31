import test from 'node:test';import assert from 'node:assert/strict';
import {ZAPF,zapfX,zapfTrifft,prostKipp,prostJetzt} from './braeu.mjs';
test('Zapfstrahl: stetig, bleibt auf der Fahrbahn, besucht alle drei Spuren',()=>{let a=zapfX(0),s=new Set();for(let b=0;b<16;b+=.02){const x=zapfX(b);assert.ok(Math.abs(x)<=ZAPF.spur+1e-9);assert.ok(Math.abs(x-a)<.12);a=x;s.add(Math.round(x/ZAPF.spur));}assert.deepEqual([...s].map(v=>v+0).sort((p,q)=>p-q),[-1,0,1]);});
test('Zapfstrahl: Kette ist immer mit Lenken erreichbar (hoechstens eine Spur je 16 m)',()=>{const bl=60/ZAPF.bpm;for(let b=0;b<16;b+=.25){let x=null;for(let k=0;k<ZAPF.n;k++){const y=zapfX(b+k*ZAPF.abstand/30/bl,k);if(x!==null)assert.ok(Math.abs(y-x)<=2*ZAPF.spur);x=y;}}assert.ok(zapfTrifft(zapfX(3,1),3,1));});
test('Prost: stetig, stoesst alle acht Schlaege zusammen',()=>{let a=prostKipp(0);assert.ok(a>.99);for(let b=0;b<8;b+=.01){const v=prostKipp(b);assert.ok(Math.abs(v-a)<.05,b);a=v;}assert.ok(prostKipp(7.999)>.98);assert.ok(prostJetzt(0)&&prostJetzt(7.8)&&!prostJetzt(4));});
test('Musikschleife hat ganze Zyklen',()=>assert.ok(Math.abs(71.111111*ZAPF.bpm/60/ZAPF.cyc-12)<1e-3));
