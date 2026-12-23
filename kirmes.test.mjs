import test from 'node:test';import assert from 'node:assert/strict';
import {KM,lukasHoehe,lukasVoll,lukasSprung,magnetKraft,magnetZug} from './kirmes.mjs';
test('Lukas: Zeiger bleibt 0..1, springt nicht und steht im Trefferfenster oben',()=>{let v=lukasHoehe(0);for(let b=0;b<24;b+=.01){const h=lukasHoehe(b);assert.ok(h>=.05&&h<=1);assert.ok(Math.abs(h-v)<.05);v=h;if(lukasVoll(b))assert.ok(h>.8);}});
test('Lukas: Trefferfenster fair (35-45 %), Volltreffer springt hoeher',()=>{let n=0;for(let i=0;i<6000;i++)if(lukasVoll(i/1000))n++;assert.ok(n/6000>.35&&n/6000<.45);assert.ok(lukasSprung(4)>lukasSprung(1)&&lukasSprung(1)>5);});
test('Magnete: nie ziehen beide Seiten voll, fast immer zieht eine',()=>{let leer=0;for(let b=0;b<48;b+=.05){const a=magnetKraft(b,0),c=magnetKraft(b,1);assert.ok(a>=0&&a<=1&&Math.min(a,c)<.01);if(Math.max(a,c)<.5)leer++;}assert.ok(leer/960<.15);});
test('Magnete: Zug fuehrt zur Spur, dort null, ausserhalb der Reichweite null',()=>{assert.ok(magnetZug(-6,KM.spur,1,0)>0);assert.ok(magnetZug(8,KM.spur,1,0)<0);assert.equal(magnetZug(KM.spur,KM.spur,1,0),0);assert.equal(magnetZug(0,KM.spur,1,KM.reich+1),0);});
