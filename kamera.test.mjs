import test from 'node:test';import assert from 'node:assert/strict';import {INTRO,FIN,ease,introShot,finShot,slowmo} from './kamera.mjs';
test('Startkamera: vier Einstellungen in fester Reihenfolge, luekenlos',()=>{const s=[];for(let t=0;t<=INTRO.total;t+=.05){const q=introShot(t);assert.ok(q.u>=0&&q.u<=1);if(s.at(-1)!==q.k)s.push(q.k);}assert.deepEqual(s,['kran','feld','held','schwenk']);});
test('Kurzfassung beginnt bei der Nahaufnahme',()=>assert.equal(introShot(INTRO.total-INTRO.kurz).k,'held'));
test('Zielkamera: Linie, Jubel, dann erst die Tafel',()=>{assert.equal(finShot(0).k,'linie');assert.equal(finShot(2.5).k,'jubel');assert.equal(finShot(FIN.tafel).k,'held');assert.ok(FIN.tafel>=FIN.held&&FIN.tafel<6);});
test('Zeitlupe laeuft stetig auf 1 zurueck',()=>{let v=slowmo(0);for(let t=0;t<3;t+=.02){const n=slowmo(t);assert.ok(n>=v-1e-9&&n-v<.05);v=n;}assert.equal(v,1);assert.equal(ease(-1),0);assert.equal(ease(2),1);});
