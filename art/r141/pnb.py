# Direktstart je Strecke (Konsolenweg), alle P-Zugriffe ab Seitenstart; meldet auch Zugriffe auf nicht geladene Dateien
import json,sys,re,os
from playwright.sync_api import sync_playwright
from kons_ua import UA
t=int(sys.argv[1]);src=open('wiesnkart/game.js').read();late=eval(re.search(r"ALLE_SPAETEN=(\[.*?\])",src).group(1))
assert src.count(',P={};')==1
s2=src.replace(',P={};',",P=new Proxy({},{get(t,k){if(typeof k==='string'){(window.__p??=new Set()).add(k);if(!t[k])(window.__f??=new Set()).add(k)}return t[k];}});")
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--mute-audio'])
    c=b.new_context(viewport={'width':960,'height':540},user_agent=UA,service_workers='block');pg=c.new_page();pg.set_default_timeout(100000);er=[];pg.on('pageerror',lambda e:er.append(str(e)[:200]))
    pg.on('console',lambda m:er.append(m.text[:200]) if m.type=='error' else None)
    pg.route('**/game.js*',lambda r:r.fulfill(body=s2,content_type='text/javascript'))
    G=json.dumps({'menue':False,'mode':'roam' if t==99 else 'single','selected':t,'lastRaceSel':0,'gp':{'active':False,'race':0,'points':{}},'gpCup':'brezn','cc':100,'colorIndex':0,'vonWelt':None})
    pg.add_init_script("sessionStorage.setItem('wk-umzug',JSON.stringify({...%s,t:Date.now()}))"%G)
    pg.goto('http://127.0.0.1:4218/?test=1&tv=1&kons=1');pg.wait_for_function("window.rallyTest&&document.getElementById('loader').hidden");pg.evaluate('rallyTest.ready()');pg.wait_for_timeout(2500);pg.evaluate("rallyTest.dbg.manual=true;0")
    sp=pg.evaluate("JSON.stringify(rallyTest.speicher())")
    for f in (.1,.3,.5,.7,.9):pg.evaluate(f"rallyTest.drive({f}*rallyTest.laenge(),0,30,60);rallyTest.kamNah();rallyTest.step(1);0")
    if t!=99:
        for it in ('banana','red3','shell','star','coin','bolt'):
            try:pg.evaluate(f"rallyTest.setItem('{it}');rallyTest.upd(20);0")
            except Exception:pass
    pg.screenshot(path=f'/tmp/pnb{t}.jpg',type='jpeg');r=pg.evaluate("[...__p]");f=pg.evaluate("[...(window.__f||[])]")
    use=[x for x in late if x in r];json.dump(use,open(f'pnb_{t}.json','w'));print(t,'fehlt:',[x for x in late if x in f] if len(sys.argv)>2 else '',len(use),sp[:90],er,flush=True);os._exit(0)
