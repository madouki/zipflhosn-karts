import test from 'node:test';import assert from 'node:assert/strict';
import {eindampfen,normalen,farben} from './dampf.mjs';
const quad=()=>{const p=[0,0,0,1,0,0,1,1,0,0,0,0,1,1,0,0,1,0],n=[],c=[];for(let i=0;i<6;i++){n.push(0,0,1);c.push(.5,.25,.036,1);}return {position:{array:new Float32Array(p),itemSize:3},normal:{array:new Float32Array(n),itemSize:3},color:{array:new Float32Array(c),itemSize:4}};};
test('gleiche Ecken nur einmal, Dreiecke bleiben',()=>{const e=quad(),r=eindampfen(e);assert.equal(r.attrs.position.array.length,12);assert.equal(r.index.length,6);
 for(let i=0;i<6;i++)for(let j=0;j<3;j++)assert.equal(r.attrs.position.array[r.index[i]*3+j],e.position.array[i*3+j]);assert.ok(r.nachher<r.vorher*.5);});
test('verschiedene Farben werden nicht verschmolzen',()=>{const e=quad();e.color.array[0]=.9;const r=eindampfen(e);assert.equal((r.index?r.attrs.position.array.length/3:6),r.index?5:6);});
test('Farbe und Normale genau genug',()=>{assert.ok(Math.abs(farben(new Float32Array([.036]))[0]/65535-.036)<1e-4);assert.deepEqual([...normalen(new Float32Array([0,-1,1]))],[0,-127,127,0]);});
test('Leuchtfarben ueber 1 bleiben unangetastet',()=>{const e=quad();e.color.array[0]=1.4;const r=eindampfen(e);assert.ok(r.attrs.color.array instanceof Float32Array);assert.ok(Math.abs(r.attrs.color.array[0]-1.4)<1e-6);});
test('ohne Index bleibt die Reihenfolge',()=>{const r=eindampfen(quad(),false);assert.equal(r.index,null);assert.equal(r.attrs.position.array.length,18);});
