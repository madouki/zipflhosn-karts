import test from 'node:test';import assert from 'node:assert/strict';
import {SB,schneeWachsen,schneeRadius,imSchnee,schneeSchub,ballTrifft} from './schnee.mjs';
test('Ball ist nach rund einer Sekunde Renntempo voll, Stehen bringt nichts',()=>{let k=0,t=0;while(k<1&&t<5){k=schneeWachsen(k,1/60,28);t+=1/60;}assert.ok(t>.9&&t<1.2);assert.equal(schneeWachsen(.2,1,0),.2);});
test('Radius waechst stetig bis zum Hoechstwert',()=>{let v=0;for(let k=0;k<=1;k+=.05){const r=schneeRadius(k);assert.ok(r>v);v=r;}assert.ok(Math.abs(schneeRadius(1)-SB.rMax)<1e-9);assert.ok(schneeRadius(5)<=SB.rMax);});
test('Streifen: nur innerhalb von Laenge und Breite',()=>{assert.ok(imSchnee(10,40,3,4));assert.ok(!imSchnee(-1,40,4,4));assert.ok(!imSchnee(10,40,-4,4));});
test('Schub: kleiner Ball zerfaellt, voller Ball gibt am meisten',()=>{assert.equal(schneeSchub(.1),null);assert.ok(schneeSchub(1)>schneeSchub(.9)&&schneeSchub(.9)>schneeSchub(.4));});
test('Treffer nur in der Naehe',()=>{assert.ok(ballTrifft(1,1,1.7));assert.ok(!ballTrifft(6,0,1.7));assert.ok(!ballTrifft(0,5,1.7));});
