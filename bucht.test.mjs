import test from 'node:test';import assert from 'node:assert/strict';
import {KR,kroeteX,kroeteV,kroeteTrifft,kroeteSprung,kroeteTon} from './bucht.mjs';
test('Schildkroeten bleiben auf der Fahrbahn und Nachbarn nah beieinander',()=>{for(let b=0;b<32;b+=.1)for(let i=0;i<KR.n;i++){assert.ok(Math.abs(kroeteX(b,i))<=KR.spur+1e-9);if(i)assert.ok(Math.abs(kroeteX(b,i)-kroeteX(b,i-1))<2.4);}});
test('Geschwindigkeit passt zur Querlage',()=>{const e=1e-4;for(const b of [0,3,7.7])assert.ok(Math.abs((kroeteX(b+e,1)-kroeteX(b,1))/e-kroeteV(b,1))<1e-2);});
test('Treffer nur auf dem Panzer und nicht im Ueberflug',()=>{assert.ok(kroeteTrifft(1,1,0));assert.ok(!kroeteTrifft(5,0,0));assert.ok(!kroeteTrifft(0,0,6));});
test('Sprung reicht bei Renntempo genau bis zum naechsten Panzer',()=>{for(const g of [28,34])for(const v of [26,30,34]){const w=2*kroeteSprung(v,g)/g*v;assert.ok(Math.abs(w-KR.abstand)<KR.r,`${g} ${v} ${w}`);}});
test('Tonleiter steigt',()=>{for(let n=2;n<=6;n++)assert.ok(kroeteTon(n)>kroeteTon(n-1));});
test('wer bei Renntempo die Spur haelt, trifft alle vier Panzer',()=>{for(let b0=0;b0<16;b0+=.5)for(let i=1;i<KR.n;i++)assert.ok(Math.abs(kroeteX(b0+i*KR.abstand/28*KR.bpm/60,i)-kroeteX(b0,0))<.6);});
