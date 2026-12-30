import test from 'node:test';import assert from 'node:assert/strict';
import {HAM,hamU,hamLift,hamHits,hamHot,hamGlow,hamOn} from './schmiede.mjs';
test('Hammer: Hub stetig zwischen 0 und 1, unten beim Schlag',()=>{let a=hamLift(0);assert.equal(a,0);for(let u=0;u<1;u+=.002){const h=hamLift(u);assert.ok(h>=0&&h<=1);assert.ok(Math.abs(h-a)<.06);a=h;}assert.ok(hamLift(.9999)<.01);});
test('Hammer: plaettet nur, wenn er tief ist, und nie auf heisser Platte',()=>{for(let u=0;u<1;u+=.002){if(hamHits(u))assert.ok(hamLift(u)<.72);if(hamHot(u)){assert.ok(!hamHits(u));assert.ok(hamGlow(u)>.5);}}});
test('Hammer: Dreierschlag ist mit 30 m/s im Rhythmus fahrbar',()=>{const bl=60/HAM.bpm;let n=0;for(let b0=0;b0<8;b0+=.25){let ok=true;for(let k=0;k<3;k++)if(!hamHot(hamU(b0+k*9/30/bl,k)))ok=false;if(ok)n++;}assert.ok(n>=6);});
test('Hammer: Musikschleife hat ganze Zyklen',()=>assert.ok(Math.abs(64.719101*HAM.bpm/60/HAM.cyc-24)<1e-3));

test('Riesenhaemmer: Gasse daneben bleibt frei, Dreierschlag ist im Rhythmus fahrbar',()=>{assert.ok(!hamOn(-3.9-HAM.offG,HAM.gross));assert.ok(hamOn(0,HAM.gross));const bl=60/HAM.bpm;let n=0;for(let b0=0;b0<8;b0+=.25){let ok=true;for(let k=0;k<3;k++)if(!hamHot(hamU(b0+k*HAM.weit/30/bl,k)))ok=false;if(ok)n++;}assert.ok(n>=4,''+n);});
