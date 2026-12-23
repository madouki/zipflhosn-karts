import test from 'node:test';import assert from 'node:assert/strict';
import {GL,glockeX,glockeWinkel,balgSprung,glockeTrifft,glockeTon} from './glocken.mjs';
test('Glocke bleibt ueber der Fahrbahn und ist von der Mitte aus fast immer erreichbar',()=>{let n=0,k=0;for(let b=0;b<32;b+=.05){const x=glockeX(b);assert.ok(Math.abs(x)<=GL.aus+1e-9);if(Math.abs(x)<=GL.r)n++;k++;}assert.ok(n/k>.5&&n/k<.85);});
test('Sprung: bei Renntempo ist man unter der Glocke in Trefferhoehe',()=>{for(const g of [28,32,36])for(const v of [24,28,33]){const vy=balgSprung(v,g),t=GL.vor/v,y=vy*t-g*t*t/2;assert.ok(glockeTrifft(0,0,y),`${g} ${v} ${y.toFixed(1)}`);}});
test('am Boden und weit daneben kein Treffer',()=>{assert.ok(!glockeTrifft(0,0,0)&&!glockeTrifft(0,5,4)&&!glockeTrifft(6,0,4));});
test('Dreiklang C-E-G und Winkel',()=>{assert.ok(Math.abs(glockeTon(2)/glockeTon(0)-1.498)<.01);assert.ok(Math.abs(Math.sin(glockeWinkel(3,7))*7-3)<1e-9);});
