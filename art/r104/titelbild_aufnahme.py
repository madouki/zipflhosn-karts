from rec import *
P=open('/home/claude/s65.py').read();a=P.index("void 0;window.put=");PUT=P[a:P.index('""")',a)]
WX="rallyTest.wxForce([1,2,3].map(()=>({tod:'day',wx:'clear',ev:null})))"
def key(W,H,out,pos,cam):
    def f(pg):
        prep(pg);pg.evaluate("rallyTest.setTrack(0)");pg.evaluate("rallyTest.ready()");pg.evaluate("rallyTest.dbg.manual=true");hq(pg)
        pg.evaluate("rallyTest.start();rallyTest.dbg.manual=true;"+WX+";rallyTest.upd(420)")
        print(pg.evaluate("JSON.stringify(rallyTest.racers().map(r=>[r.id,r.name,r.driver,r.body]))"))
        SET="(()=>{const R=rallyTest.racers(),Q=%s;R.forEach((r,k)=>{const q=Q[k]||[-60-k*6,0,0],a=rallyTest.posAt(q[0],q[1],0),b=rallyTest.posAt(q[0]+1,q[1],0);r.distance=q[0]<0?q[0]+2000:q[0];r.offset=q[1];r.x=a[0];r.y=a[1];r.z=a[2];r.h=Math.atan2(b[0]-a[0],b[2]-a[2])+(q[2]||0);r.speed=26;r.vx=Math.sin(r.h)*26;r.vz=Math.cos(r.h)*26;r.vy=0;r.air=false;r.stun=0;r.rescue=null;r.lastGround=a[1];r.boost=k<3?1:0;});return 1})()"%json.dumps(pos)
        for _ in range(3):pg.evaluate(SET);pg.evaluate("rallyTest.step(2,1/60)")
        c=[pg.evaluate("rallyTest.posAt(%f,%f,0)"%(d,o)) for d,o,_ in cam[:2]]
        d=pg.evaluate("rallyTest.shot(%s);%s.toDataURL('image/png')"%(','.join('%.3f'%v for v in (c[0][0],c[0][1]+cam[0][2],c[0][2],c[1][0],c[1][1]+cam[1][2],c[1][2],cam[2])),G));open(out,'wb').write(base64.b64decode(d.split(',')[1]));print(out)
    run(f,W,H,port=4218,q='?test=1&xmas=0')
import json
POS={'0':[23,-1.0,.16],'1':[19,4.3,-.12],'2':[17,-5.4,.12],'3':[11,1.6,0],'4':[6,-2.6,0],'5':[4,5.4,0],'6':[1,-5.8,0]}
q=[POS[str(i)] for i in range(7)]
if __name__=='__main__':
    if 'l' in sys.argv[1]:key(1920,1080,'shots/key_l.png',q,[(33.5,.6,3.1),(4,.2,3.6),46])
    if 'p' in sys.argv[1]:key(1080,1920,'shots/key_p.png',q,[(30.6,.2,3.0),(6,.1,2.6),70])
