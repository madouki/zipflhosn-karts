import test from 'node:test';import assert from 'node:assert/strict';import {almHeight,almColor,wagonAt,ALM_R0,ALM_R1} from './alm.mjs';
test('Talboden bleibt flach, Berge stehen dahinter',()=>{for(let a=0;a<6.28;a+=.1){assert.ok(almHeight(Math.cos(a)*180,Math.sin(a)*180)<0);assert.ok(almHeight(Math.cos(a)*230,Math.sin(a)*230)<34);}
 let top=0;for(let a=0;a<6.28;a+=.02)for(let r=ALM_R0;r<ALM_R1;r+=10)top=Math.max(top,almHeight(Math.cos(a)*r,Math.sin(a)*r));assert.ok(top>120&&top<215,'Gipfel '+top);});
test('Farben: unten gruen, oben weiss',()=>{const a=almColor(5,.1,10,10),b=almColor(170,.4,10,10);assert.ok(a[1]>a[0]&&a[1]>a[2]);assert.ok(Math.min(...b)>.7);});
test('Festwagen faehrt vorwaerts, macht Pause und beginnt von vorn',()=>{const q=t=>wagonAt(t,120,12);assert.ok(q(5).x>q(4).x);assert.equal(q(11).on,false);assert.ok(Math.abs(q(5).x-q(18).x)<1e-6);assert.equal(q(0).on,false);assert.equal(q(2).k,1);});
