# Speicheraufschluesselung ueber Chromes memory-infra: Seitenprozess + Grafikprozess
import sys,json,subprocess
from playwright.sync_api import sync_playwright
from kons_ua import UA
Q=sys.argv[1] if len(sys.argv)>1 else ''
def dump(b,s,n):
    s.send('Tracing.start',{'transferMode':'ReturnAsStream','traceConfig':{'includedCategories':['disabled-by-default-memory-infra'],'excludedCategories':['*'],'memoryDumpConfig':{'triggers':[]}}})
    r=s.send('Tracing.requestMemoryDump',{'deterministic':True,'levelOfDetail':'detailed'})
    box={};s.once('Tracing.tracingComplete',lambda e:box.update(e));s.send('Tracing.end')
    while 'stream' not in box:PG.wait_for_timeout(50)
    t=''
    while 1:
        x=s.send('IO.read',{'handle':box['stream'],'size':4000000});import base64
        t+=base64.b64decode(x['data']).decode('utf8','ignore') if x.get('base64Encoded') else x['data']
        if x['eof']:break
    ev=json.loads(t)['traceEvents'];nm={e['pid']:e['args']['name'] for e in ev if e['name']=='process_name'}
    P={}
    for e in ev:
        d=e.get('args',{}).get('dumps') if e.get('ph')=='v' else None
        if not d:continue
        q=P.setdefault(e['pid'],{'a':{},'t':0})
        if 'process_totals' in d:q['t']=int(d['process_totals'].get('private_footprint_bytes','0'),16)
        for k,v in d.get('allocators',{}).items():
            z=v.get('attrs',{}).get('effective_size') or v.get('attrs',{}).get('size')
            if z and z['type']=='scalar':q['a'][k]=int(z['value'],16)
    print('==',n,flush=True)
    for pid,q in P.items():
        a=q['a'];top={}
        for k,v in a.items():
            if '/' not in k:top[k]=v/1e6
        if q['t']<150e6 and max(top.values() or [0])<20:continue
        g={}
        for k,v in a.items():
            if k.startswith('gpu/gl/'):
                h=k.split('/')
                if len(h)==4 or (len(h)==5 and h[2] in('textures','buffers','renderbuffers')):g['/'.join(h[2:3])]=g.get(h[2],0)+(v/1e6 if len(h)==4 else 0)
        print(nm.get(pid,pid),'footprint',round(q['t']/1e6),{k:round(v) for k,v in sorted(top.items(),key=lambda x:-x[1]) if v>2},'GL',{k:round(v) for k,v in g.items() if v>1},flush=True)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--mute-audio']);S=b.new_browser_cdp_session()
    c=b.new_context(viewport={'width':1920,'height':1080},user_agent=UA);PG=pg=c.new_page();pg.set_default_timeout(150000);E=[];pg.on('pageerror',lambda e:E.append(str(e)[:300]))
    def da(w=6000):
        pg.wait_for_function("document.getElementById('loader').hidden&&document.getElementById('trackLoading').hidden");pg.wait_for_timeout(w)
    def gc():
        s=c.new_cdp_session(pg);s.send('HeapProfiler.collectGarbage');h=s.send('Runtime.getHeapUsage');print({k:round(v/1e6) for k,v in h.items()})
    pg.goto('http://127.0.0.1:4218/'+Q);da();gc();dump(b,S,'menu')
    pg.evaluate("document.querySelector('.m-world').click()");pg.wait_for_timeout(1500);da();gc();dump(b,S,'welt');pg.wait_for_timeout(20000);gc();dump(b,S,'welt +20s');pg.screenshot(path='/tmp/mi.png')
    print(E);b.close()
