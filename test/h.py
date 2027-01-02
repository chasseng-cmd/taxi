# فحص سريع بحسابات جاهزة
from playwright.sync_api import sync_playwright as P
import json,time,sys
APP='/home/claude/real/app/';T='/home/claude/real/test/'
import os
RULES=os.environ.get('RULES',APP+'firestore.rules');er=[];NOM={'sub':'حي الأمير'};CF='/home/claude/pdf/cairo/files/cairo-arabic-700-normal.woff2';GEO=[];SEEN=[];STEPS=[]
HD=['المدينة القديمة','حي السعد','حي الأمير','حي الغدير','حي الحنانة','حي الزهراء','حي الإمام الحسن','حي المعلمين','حي الكرامة','حي الأنصار','حي القدس','حي القادسية','حي الجامعة','حي السلام','حي المكرمة','حي النصر','حي النداء','المجمعات السكنية','مطار النجف','الكوفة','المناذرة','الحيرة','المشخاب','ناحية القادسية','كربلاء','بغداد']
# إعادة البحث فوراً (بالتطبيق تصير وحدها كل نص دقيقة)
def again(g):g.evaluate("()=>{document.querySelector('#zza')?.remove();const b=document.createElement('button');b.id='zza';b.dataset.a='again';document.querySelector('#v').append(b);b.click()}")
def serve(r):
    u=r.request.url;h=lambda t:{'access-control-allow-origin':'*','content-type':t}
    if 'config.js' in u:return r.fulfill(content_type='text/javascript',body='export const firebaseConfig={apiKey:"x"}')
    if 'firebasejs' in u:return r.fulfill(path=T+'mockr.js',headers=h('text/javascript'))
    if 'rules.mjs' in u:return r.fulfill(path='/home/claude/real/rules/rules.mjs',headers=h('text/javascript'))
    if 'rules.txt' in u:return r.fulfill(path=RULES,headers=h('text/plain'))
    if 'leaflet.min.js' in u:return r.fulfill(path='/tmp/leaflet.min.js',headers=h('text/javascript'))
    if 'maplibre-gl@' in u:return r.fulfill(path='/home/claude/nv/x_maplibre-gl-5.24.2.tgz/package/dist/'+u.split('/')[-1],headers=h('text/css' if u.endswith('css') else 'text/javascript'))
    if 'rtl-text' in u:return r.fulfill(path='/home/claude/nv/x_mapbox-mapbox-gl-rtl-text-0.3.0.tgz/package/dist/mapbox-gl-rtl-text.js',headers=h('text/javascript'))
    if u.endswith('openfreemap.org/planet') and GEO:return r.fulfill(json={'tilejson':'3.0.0','tiles':['https://tiles.openfreemap.org/t/{z}/{x}/{y}.pbf'],'minzoom':0,'maxzoom':14},headers=h('application/json'))
    if 'openfreemap.org/t/' in u:
        import tiles;z,x,y=[int(q) for q in u.split('/t/')[1].split('.')[0].split('/')];import time as _t;(_t.sleep(0) if not os.environ.get('SLOW') else r.abort());return None if os.environ.get('SLOW') else r.fulfill(body=tiles.tile(z,x,y),headers=h('application/x-protobuf'))
    if 'fonts.googleapis' in u:return r.fulfill(body='@font-face{font-family:Cairo;font-weight:200 1000;src:url(https://fonts.gstatic.com/a.woff2)}',headers=h('text/css'))
    if 'fonts.gstatic' in u:return r.fulfill(path=CF,headers=h('font/woff2'))
    if 'leaflet.min.css' in u:return r.fulfill(path='/tmp/leaflet.min.css',headers=h('text/css'))
    if 'app.test/geo/' in u:return r.fulfill(path=APP+'geo/'+__import__('urllib.parse').parse.unquote(u.split('/')[-1].split('?')[0]),headers=h('application/json'))
    if 'app.test/srv/' in u:return r.fulfill(path=APP+'srv/'+u.split('/')[-1].split('?')[0],headers=h('text/javascript'))
    if 'app.test/api/bal' in u:return r.fulfill(json={'on':1 if SV else 0}) if r.request.method=='GET' else r.fulfill(status=404,json={'e':'off'})
    if 'app.test/api/push' in u:return r.fulfill(json=PUSH(r.request)) if PUSH else r.fulfill(status=404)
    if 'app.test' in u:
        n=u.split('/')[-1].split('?')[0] or 'index.html';return r.fulfill(**({'body':__import__('re').sub(r' integrity="[^"]*"','',open(APP+n).read())} if n=='index.html' else {'path':APP+n}),**({'headers':{'content-type':'text/html','content-security-policy':CSP}} if n=='index.html' else {})) if os.path.exists(APP+n) and n!='version.txt' else r.fulfill(status=404)
    if 'nominatim' in u and 'reverse' in u:return r.fulfill(json={'name':'شارع','address':{'suburb':NOM['sub']}})
    if 'nominatim' in u:SEEN.append(u);return r.fulfill(json=NOM['l'] if NOM.get('l') else [{'display_name':'مكان، النجف','lat':'31.90','lon':'44.45',**NOM.get('hit',{})}])
    if 'router.project' in u and ROUTE=='off':return r.abort()
    if 'router.project' in u:
        a,b=[tuple(map(float,q.split(','))) for q in u.split('/')[-1].split('?')[0].split(';')];pts=[[a[0]+(b[0]-a[0])*i/20,a[1]+(b[1]-a[1])*i/20] for i in range(21)]
        return r.fulfill(json={'routes':[{'distance':ROUTE(a,b) if ROUTE else 5000,'duration':600,'geometry':{'coordinates':pts},'legs':[{'steps':STEPS}]}]})
    r.abort()
CSP=[l.split(':',1)[1].strip() for l in open(APP+'_headers') if 'Content-Security' in l][0].replace("script-src 'self'","script-src 'self' https://app.test")
# SV=1: كل دفع وشحن وتحويل يمشي على عمليات السيرفر الحقيقية (srv/ops.js) على قاعدة الفحص
SV=os.environ.get('SV')=='1'
SVJ='''(()=>{const F=window.fetch.bind(window);window.__sv=[];window.fetch=async(u,o)=>{if(!/api\\/bal$/.test(String(u))||o?.method!=='POST')return F(u,o);if(window.__svNet){window.__svNet--;if(window.__svLate)await go(o);throw Error('net')}return go(o)};
const go=async o=>{const{run}=await import('/srv/ops.js'),{TS,NOW}=await import('/srv/fs.js'),L=()=>JSON.parse(localStorage.db||'{}'),dec=v=>v&&typeof v==='object'?'__t'in v?new TS(v.__t):Array.isArray(v)?v.map(dec):Object.fromEntries(Object.entries(v).map(([k,x])=>[k,dec(x)])):v,enc=v=>v===NOW?{__t:Date.now()}:v instanceof TS?{__t:v.ms}:v&&typeof v==='object'?Array.isArray(v)?v.map(enc):Object.fromEntries(Object.entries(v).filter(([,x])=>x!==undefined).map(([k,x])=>[k,enc(x)])):v;
const ER=(c,x)=>Object.assign(Error(c),{code:c,...x}),put=w=>{const d=L();for(const[p,{k,d:v}]of w){if(k==='up'&&!d[p])throw ER('gone');if(k==='add'&&d[p])throw ER('dup');if(k==='del')delete d[p];else d[p]=k==='up'?{...d[p],...enc(v)}:enc(v)}localStorage.db=JSON.stringify(d);dispatchEvent(new Event('storage'))};
const st={tx:async f=>{for(let n=0;n<6;n++){const c=new Map,w=new Map,x={all:async(...p)=>{const d=L();for(const q of p)if(!c.has(q))c.set(q,JSON.stringify(d[q]??null));return p.map(q=>dec(JSON.parse(c.get(q))))},get:async p=>(await x.all(p))[0],up(p,d){const o=w.get(p);w.set(p,o?{...o,d:{...o.d,...d}}:{k:'up',d})},add(p,d){w.set(p,{k:'add',d})},put(p,d){w.set(p,{k:'put',d})},del(p){w.set(p,{k:'del'})}};let r;try{r=await f(x)}catch(e){if(e.keep)put(new Map([[e.keep[0],{k:'up',d:e.keep[1]}]]));throw e}const d=L();if([...c].some(([p,v])=>JSON.stringify(d[p]??null)!==v))continue;put(w);return r}throw ER('srv')}};
const b=JSON.parse(o.body),cf=dec(L()['config/main']||{});let j,s=200;try{j={ok:1,...await run(st,b.op,b.a,{u:sessionStorage.u,at:Date.now()/1000,now:Date.now(),cfg:{...cf,rate:cf.rate||{}}})}}catch(e){if(!e.code)console.error('bal '+b.op+' '+e.stack);j={e:e.code||'srv',left:e.left};s=409}window.__sv.push([b.op,j]);if(window.__svLog)console.log(b.op,JSON.stringify(j));return new Response(JSON.stringify(j),{status:s,headers:{'content-type':'application/json'}})}})()'''
PUSH=None;ROUTE=None;FIXD={k:True for k in['النجف','الكوفة','المناذرة','الحيرة','المشخاب','ناحية القادسية','كربلاء','بغداد']}  # الفحوصات القديمة على الأسعار الثابتة
TS=lambda ms:{'__t':ms}
now=lambda:int(time.time()*1000)
ph={'a':'07705550100','d':'07705550101','c':'07705550103','m':'07705550104','d2':'07705550102','g':'07705550105'}
def seed(**cfg):
    U=lambda k,n,r,g,**x:{'name':n,'phone':ph[k],'role':r,'g':g,'ver':ph[k],'bal':0,**x}
    D=lambda k,n,**x:{'name':n,'phone':ph[k],'car':'كورولا صفراء','plate':'نجف ١١١٢٢','fem':False,'ok':1,'sub':TS(0),'claim':False,'payTo':'زين كاش: 07705550101','photo':'','cr':20000,'addr':'حي الأمير','carPic':'data:image/jpeg;base64,AAAA',**x}
    rate={'near':3000,'far':4000,'man':6000,'km':250,'sub':25000,'free':30,'off':0,'ref':500,'com':15,'wd':5000,'loyN':0,'loyV':3000,'whN':5,'crG':5000,'cbM':50000,'refN':3,'whV':100,'whK':30,'whR':2,'whG':2,'vipP':0,'tcA':2}
    rate.update(cfg.pop('rate',{}))
    return {'admins/u'+ph['a']:{},'users/u'+ph['a']:U('a','غسان','c','m'),'users/u'+ph['d']:U('d','أبو علي','d','m'),'users/u'+ph['d2']:U('d2','أبو حسن','d','m'),
     'users/u'+ph['c']:U('c','نور حسين','c','f'),'users/u'+ph['m']:U('m','مهند','c','m'),'users/u'+ph['g']:U('g','أبو الدكان','c','m'),
     'drivers/u'+ph['d']:D('d','أبو علي'),'drivers/u'+ph['d2']:D('d2','أبو حسن'),
     'config/main':{'kmT':dict(FIXD),'crOn':True,'cbOn':True,'verOn':True,'pinOn':True,'pin2':True,'net':{'on':True,'p':[5,4,3,2,1]},'payTo':'wallet-admin','rate':rate,**({'sv':True} if SV else {}),**cfg}}
class H:
    ask=False
    def __init__(s,p,db,geo=(32.0305,44.3655)):
        s.b=p.chromium.launch(args=['--process-per-site']);s.x=s.b.new_context(viewport={'width':390,'height':844},permissions=['geolocation','clipboard-read','clipboard-write'],geolocation={'latitude':geo[0],'longitude':geo[1]});s.x.route('**/*',serve)
        g=s.x.new_page();g.goto('https://app.test/');g.evaluate("([d,p])=>{localStorage.db=JSON.stringify(d);localStorage.pw=JSON.stringify(p)}",[db,{v+'@phone.banat-taxi.app':'secret1' for v in ph.values()}]);g.close()
    def page(s,k,wait='#v h2,#v .bnd,#v .main,#v [data-qk]'):
        g=s.x.new_page();g.on('pageerror',lambda e:er.append(k+' '+str(e)));g.on('console',lambda m:er.append(k+' '+m.text[:300]) if m.type=='error' and 'net::' not in m.text and '404' not in m.text else None);g.on('dialog',lambda d:d.accept())
        g.add_init_script(f"sessionStorage.u='u{ph[k]}'")
        if SV:g.add_init_script(SVJ)
        # السائق بالفحص واگف يم الزبون: شرط «تحرك أول» يشتغل بس بالفحص الخاص بيه (h.still)
        if not getattr(s,'still',False):g.add_init_script('window.__mv=1')
        g.add_init_script('window.__cf??=1')
        if k=='a' and not getattr(s,'fold',False):g.add_init_script("setInterval(()=>document.querySelectorAll('details.fold:not([open])').forEach(e=>e.open=true),100)")
        if not getattr(s,'keep',False):g.add_init_script("setInterval(()=>{document.querySelectorAll('details.tmo:not([open])').forEach(e=>e.open=true);},100)")
        if not s.ask:g.add_init_script("setInterval(()=>{document.querySelector('#pkl [data-i=m]')?.click();const p=document.getElementById('pk'),b=document.getElementById('pks');if(p&&!p.hidden&&b&&!b.hidden)b.click();const n=document.querySelector('#nv:not([hidden]) [data-a=nav]');if(n&&!n.disabled)n.click()},50)")

        # اختيار الحي انشال من الشاشة. الفحوصات القديمة تختاره من هاي القائمة، ونفس دالة التطبيق تشتغل
        if (k!='a' or getattr(s,'asel',False)) and not getattr(s,'nosel',False):g.add_init_script("setInterval(()=>{const b=document.querySelector('#v .gvr,#v .srg');if(!b||document.querySelector('#v [data-s=to]'))return;const e=document.createElement('select');e.dataset.s='to';let l=[];try{l=(JSON.parse(localStorage.db)['config/main'].places||[]).map(p=>p.n)}catch(x){}const d=%s;e.innerHTML='<option selected disabled value=\"\"></option>'+[...new Set([...l,...d])].map(n=>'<option>'+n+'</option>').join('');b.after(e)},40)"%json.dumps(HD,ensure_ascii=False))
        g.goto('https://app.test/');g.wait_for_selector(wait);g.wait_for_timeout(500);return g
    def db(s,g,k=None):
        d=json.loads(g.evaluate('localStorage.db'));return d if k is None else d.get(k)
    def put(s,g,k,v):g.evaluate("([k,v])=>{const d=JSON.parse(localStorage.db);d[k]={...d[k],...v};localStorage.db=JSON.stringify(d);dispatchEvent(new Event('storage'))}",[k,v])
    def trips(s,g):return {k:v for k,v in s.db(g).items() if k.startswith('trips/')}
def w(g,t,ms=7000):g.wait_for_function('t=>document.querySelector("#v").innerText.includes(t)',arg=t,timeout=ms)
def dch(g,n):
    # تغيير الوجهة وقت الرحلة بالبحث
    g.click('#dchb [data-qk=dch]');g.wait_for_selector('#pq');g.fill('#pq',n);g.wait_for_timeout(700);g.locator('#qr .crow',has=g.locator(f'b:text-is("📍 {n}")')).first.click()
def toast(g):return g.inner_text('#toast')
# الدفعة ٤: الأجرة من محفظة الزبون زرين، وبداخلها ثلاث طرق. الكاميرا ما تفتح بالفحص فيطلع زر الرقم
def wopen(d,t):
    if d.locator(f'[data-nc="{t}|w"]').count():d.click(f'[data-nc="{t}|w"]');d.wait_for_timeout(250)
def num0(g,i,b='br:num0|'):g.wait_for_selector(f'[data-tz="{b}"]');g.click(f'[data-tz="{b}"]');g.fill('#brcn',i);g.click('#brc .main');g.wait_for_timeout(500)
def wcard(d,t,i):wopen(d,t);d.click(f'[data-tz="br:crd|{t}"]');num0(d,i)
def wpin(d,t):wopen(d,t);d.click(f'[data-tz="br:dead|{t}"]');d.wait_for_selector('#brdp')
def lkn(g,i):g.click('[data-tz="br:lk0|"]');g.click('[data-tz="br:lnk|"]');g.wait_for_selector('#brkn');g.fill('#brkn',i);g.click('#brk button');g.wait_for_timeout(500)
def wpg(g,pg):
    if g.locator('[data-nav=home]').first.is_visible():g.click('[data-nav=home]');g.wait_for_timeout(250)
    g.click('[data-nav=acc]');g.wait_for_timeout(300);g.click('.wlc');g.wait_for_timeout(500)
    for x in pg.split('>'):g.locator(f'#v [data-pg={x}]').first.click();g.wait_for_timeout(500)
def agn(g,i,k='p'):
    if not g.locator('#tznn').count():
        if g.locator('[data-tz="agc|"].main').count():g.click('[data-tz="agc|"].main');g.click(f'[data-tz="agk|{k}"]')
        else:g.click('[data-tz="scan|ag"]')
        g.wait_for_selector('#tznn')
    g.fill('#tznn',i);g.wait_for_timeout(300)
def adz(g,a):g.evaluate("a=>{document.activeElement?.blur();const b=document.createElement('button');Object.assign(b.dataset,a);document.querySelector('#v').append(b);b.click();b.remove()}",a);g.wait_for_timeout(900)
def bkf(g,q):
    adz(g,{'sec':'balk'});g.wait_for_selector('#blq');g.click('#blq');g.keyboard.insert_text(q);g.wait_for_timeout(250);b=g.locator('#bll tr:not([hidden]) [data-bkc]');n=b.count();b.first.click() if n==1 else 0;g.wait_for_timeout(900);return n
import atexit;atexit.register(lambda:print('ER',er[-4:]))
def wide(g):return g.evaluate('document.documentElement.scrollWidth')
OK=[0,0]
def ck(n,c,x=''):
    OK[0 if c else 1]+=1;print('✓' if c else '❌',n,x if not c else '')
def end():print('أخطاء الصفحة:',er);print('ناجح',OK[0],'فاشل',OK[1])
