import test from 'node:test';import assert from 'node:assert/strict';
import {PR,vorhang,imVorhang,imStreusel,rezept} from './praline.mjs';
test('immer laeuft mindestens eine Haelfte, nie dauerhaft beide',()=>{let beide=0,n=0;for(let b=0;b<64;b+=.05){const a=vorhang(b,-1),c=vorhang(b,1);assert.ok(a>=0&&a<=1&&c>=0&&c<=1);assert.ok(Math.max(a,c)>=.5-1e-9);if(Math.min(a,c)>.5)beide++;n++;}assert.ok(beide/n<.05);});
test('beide Haelften gleich lang',()=>{let l=0,r=0;for(let i=0;i<1600;i++){l+=vorhang(i/100,-1);r+=vorhang(i/100,1);}assert.ok(Math.abs(l-r)<1);});
test('Vorhang liegt auf der Bahn und laesst die andere Seite frei',()=>{assert.ok(imVorhang(5,1)&&!imVorhang(-5,1));assert.ok(PR.mitte+PR.breit<10.5);});
test('Streusel und Rezept',()=>{assert.ok(imStreusel(5,30,4,4)&&!imStreusel(5,30,-4,4)&&!imStreusel(40,30,4,4));assert.ok(rezept(true).turbo>rezept(false).turbo*3);});
