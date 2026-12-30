import test from 'node:test';import assert from 'node:assert/strict';
import {bergProfil,gelaende,hoeheBei,GEL,platzBreite,platzSpur,strom,STROM,aderX,bandArt,bandSpur,schnellstesBand,scheibeSchub,tuerArt,tuerBei,TUER,lavaK,flutK,kappenSprung,aufwindVy,zeigerAbstand,abschnitt} from './umwelt.mjs';
test('Berg: trifft die Knoten, schwingt nicht ueber, laeuft ringfoermig',()=>{const f=bergProfil([[0,0],[300,20],[600,20],[800,3]],1000);for(const [d,h] of [[0,0],[300,20],[600,20],[800,3]])assert.ok(Math.abs(f(d)-h)<1e-6);let lo=9,hi=-9;for(let d=0;d<1000;d++){lo=Math.min(lo,f(d));hi=Math.max(hi,f(d));assert.ok(Math.abs(f(d+1)-f(d))<.16);}assert.ok(lo>=-1e-6&&hi<=20+1e-6);assert.ok(Math.abs(f(1000)-f(0))<1e-6);});
test('Gelaende: bleibt unter der Strasse, faellt zum Rand auf null',()=>{const p=[];for(let i=0;i<200;i++){const a=i/200*Math.PI*2;p.push(Math.cos(a)*100,Math.sin(a)*100,12+6*Math.sin(a));}const G=gelaende(p,210,120);for(let k=0;k<p.length;k+=3){const h=hoeheBei(G,p[k],p[k+1]);assert.ok(h<p[k+2]-.1,'ragt durch');assert.ok(h>p[k+2]-3,'zu tief');}assert.ok(hoeheBei(G,209,0)<.3);assert.ok(hoeheBei(G,0,0)>6);});
test('Platz: weich vom Strassenrand auf volle Breite und zurueck',()=>{const z={span:200,w:[20,26],i:0};assert.equal(platzBreite(z,-1,3),0);assert.ok(Math.abs(platzBreite(z,0,3)-8.6)<1e-9);assert.equal(platzBreite(z,100,3),26);assert.equal(platzBreite(z,100,-3),20);for(let id=0;id<12;id++)for(let r=1;r<4;r++)assert.ok(Math.abs(platzSpur(z,100,id,r))<=21);assert.notEqual(platzSpur(z,100,1,1),platzSpur(z,100,1,2));});
test('Fluss: in der Ader schnell, am Rand Gegenstroemung, Ader bleibt auf der Bahn',()=>{for(let t=0;t<30;t+=1.7)for(let s=0;s<300;s+=13){const x=aderX(s,t);assert.ok(Math.abs(x)<=4.31);assert.ok(strom('fluss',s,x,t)>9);assert.ok(strom('fluss',s,x>0?x-8:x+8,t)<0);}});
test('Baender: immer genau ein schnelles, eins rueckwaerts',()=>{for(let t=0;t<40;t+=.7){const a=[0,1,2].map(b=>bandArt(b,t));assert.deepEqual([...a].sort(),[0,1,2]);assert.equal(strom('band',0,schnellstesBand(t),t),STROM.band[0]);}assert.equal(bandSpur(0),1);assert.equal(bandSpur(9),-1);});
test('Drehscheibe: dreht wie Three um +y und haelt den Abstand',()=>{const o=scheibeSchub(0,10,.5,.1);assert.ok(o.x>0);assert.ok(Math.abs(Math.hypot(o.x,10+o.z)-10)<1e-9);});
test('Tueren: jede Runde genau eine zu, eine frei, eine golden - und nicht immer dieselbe',()=>{for(let i=0;i<4;i++){const s=new Set();for(let r=1;r<=3;r++){const a=[0,1,2].map(k=>tuerArt(i,r,k));assert.deepEqual([...a].sort(),['auf','gold','zu']);s.add(a.join());}assert.ok(s.size>=2,'Tor '+i);}TUER.off.forEach((o,k)=>assert.equal(tuerBei(o),k));});
test('Lava und Flut',()=>{assert.equal(lavaK(1,2,0),0);assert.equal(lavaK(3,2,0),1);assert.ok(lavaK(2,2,3)>0&&lavaK(2,2,3)<1);let a=0,b=0;for(let t=0;t<26;t+=.1){const k=flutK(t);assert.ok(k>=0&&k<=1);if(k===0)a++;if(k===1)b++;}assert.ok(a>70&&b>50);});
test('Kappen: Sprungweite passt zum Abstand',()=>{for(const v of [20,28,36]){const vy=kappenSprung(v,22,0,30),T=2*vy/30;assert.ok(Math.abs(v*T-22)<6,'v='+v);}});
test('Aufwind hebt, bleibt gedeckelt',()=>{let v=-20;for(let i=0;i<60;i++)v=aufwindVy(v,1/60);assert.equal(v,9.5);});
test('Zeiger: nur auf dem Zeiger, nicht dahinter',()=>{assert.ok(Math.abs(zeigerAbstand(0,10,0,15))<1e-9);assert.equal(zeigerAbstand(0,-10,0,15),99);assert.equal(zeigerAbstand(0,16,0,15),99);});
test('Etappe zaehlt drei Abschnitte',()=>{assert.equal(abschnitt(-20,2400,3),1);assert.equal(abschnitt(801,2400,3),2);assert.equal(abschnitt(2500,2400,3),3);});

test('R143 Huegel: nur abseits der Strasse, an der Strasse bleibt das Gelaende gleich', () => {
  const pts = [];
  for (let x = -100; x <= 100; x += 10) pts.push(x, 0, 6);
  const a = gelaende(pts, 200, 60), b = gelaende(pts, 200, 60, 0, 10, 7);
  let hoch = 0;
  for (let j = 0; j <= 60; j++) for (let i = 0; i <= 60; i++) {
    const x = -200 + i * a.st, z = -200 + j * a.st, d = Math.hypot(Math.max(0, Math.abs(x) - 100), z), q = b.H[j * 61 + i] - a.H[j * 61 + i];
    if (d < 20) assert.ok(Math.abs(q) < 1e-5);
    assert.ok(q >= -1e-5);
    hoch = Math.max(hoch, q);
  }
  assert.ok(hoch > 5, 'es gibt spuerbare Kuppen');
});
