import test from 'node:test';import assert from 'node:assert/strict';
import {AUS,ausU,ausWarn,ausFlug,ausTrifft,ausHeiss,ausGlut,ausAuf,ausBahn,ausSchub} from './ausbruch.mjs';
test('Ansage kommt mindestens zwei Sekunden vor dem Einschlag',()=>{assert.ok(AUS.schlag*AUS.cyc*60/178>2);});
test('Phasen ueberlappen nicht: Treffer und Schub schliessen sich aus',()=>{for(let u=0;u<1;u+=.001)assert.ok(!(ausTrifft(u)&&ausHeiss(u)));});
test('Schub lohnt laenger als der Treffer gefaehrlich ist',()=>{let t=0,h=0;for(let u=0;u<1;u+=.001){t+=ausTrifft(u);h+=ausHeiss(u);}assert.ok(h>t*8);});
test('ausU bleibt in 0..1, auch vor Rennbeginn',()=>{for(const b of [-50,-1,0,3,31.9,32,500])assert.ok(ausU(b,7)>=0&&ausU(b,7)<1);});
test('Bahn startet am Krater, endet an der Stelle und steigt dazwischen',()=>{const a={x:0,y:80,z:0},z={x:100,y:1,z:20},p=ausBahn(0,a,z),q=ausBahn(1,a,z),m=ausBahn(.3,a,z);assert.deepEqual([p.x,p.y,p.z],[0,80,0]);assert.deepEqual([q.x,q.y,q.z],[100,1,20]);assert.ok(m.y>80);});
test('Warnung, Flug und Glut liegen an der richtigen Stelle',()=>{assert.equal(ausWarn(.2),1);assert.equal(ausWarn(.3),0);assert.equal(ausFlug(.02),-1);assert.ok(ausFlug(.2)>0);assert.equal(ausFlug(.3),-1);assert.equal(ausGlut(.1),0);assert.ok(ausGlut(.4)>.8);assert.equal(ausGlut(.95),0);});
test('Trefferflaeche und Schub des Berges',()=>{assert.ok(ausAuf(1,1));assert.ok(!ausAuf(4,0));assert.ok(ausSchub(AUS.flug*AUS.cyc,[0])>.9);assert.equal(ausSchub(20,[0]),0);});
