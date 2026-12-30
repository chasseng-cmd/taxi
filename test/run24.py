from playwright.sync_api import sync_playwright as P
import json
APP='/tmp/eapp/';T='/home/claude/real/test/'
def serve(r):
    u=r.request.url
    if 'config.js' in u:return r.fulfill(content_type='text/javascript',body='export const firebaseConfig={apiKey:"x"}')
    if 'firebasejs' in u:return r.fulfill(content_type='text/javascript',path=T+'mock.js')
    if 'leaflet.min.js' in u:return r.fulfill(path='/tmp/leaflet.min.js',headers={'access-control-allow-origin':'*','content-type':'text/javascript'})
    if 'leaflet.min.css' in u:return r.fulfill(path='/tmp/leaflet.min.css',headers={'access-control-allow-origin':'*','content-type':'text/css'})
    if 'app.test' in u:
        n=u.split('/')[-1].split('?')[0] or 'index.html';return r.fulfill(path=APP+n) if n in('index.html','app.js','report.js','map.js','manifest.webmanifest') or 'icon' in n else r.fulfill(status=404)
    if 'tile.openstreetmap' in u:
        import subprocess,hashlib,os
        fn='/tmp/tiles/'+hashlib.md5(u.encode()).hexdigest();os.makedirs('/tmp/tiles',exist_ok=True)
        if not os.path.exists(fn):subprocess.run(['curl','-s','-m','15','-A','taxi-banat-dev-check','-o',fn,u])
        return r.fulfill(path=fn,content_type='image/png') if os.path.exists(fn) else r.abort()
    if 'nominatim' in u and 'reverse' in u:return r.fulfill(json={'name':'شارع الكوفة','address':{'suburb':'حي الأمير' if NOM['n']==0 else 'الغدير'}})
    if 'nominatim' in u and '/search' in u:return r.fulfill(json=[] if '%D9%84%D8%A7%D9%8A' in u else [{'name':'حي ميسان','display_name':'حي ميسان، الكوفة، النجف، العراق','lat':'32.03','lon':'44.39'}])
    if 'nominatim' in u:return r.fulfill(json=[{'display_name':'جامعة الكوفة، الكوفة، النجف، العراق','lat':'32.0205','lon':'44.3830'}])
    if 'router.project' in u:
        a,b=[tuple(map(float,q.split(','))) for q in u.split('/')[-1].split('?')[0].split(';')];pts=[[a[0]+(b[0]-a[0])*i/20,a[1]+(b[1]-a[1])*i/20] for i in range(21)]
        return r.fulfill(json={'routes':[{'distance':5000,'duration':600,'geometry':{'coordinates':pts}}]})
    if 'router.projectx' in u:return r.fulfill(json={'routes':[{'distance':5740,'duration':660,'geometry':{'coordinates':[[44.3655,32.0305],[44.3601,32.0278],[44.3480,32.0215],[44.3405,32.0177],[44.3376,32.0232],[44.3440,32.0262]]}}]})
    if 'router.projectX' in u:return r.fulfill(json={'routes':[{'distance':81000,'geometry':{'coordinates':[[44.33,32.0],[44.2,32.3],[44.025,32.616]]}}]})
    if 'fonts.g' in u:return r.continue_()
    r.abort()
def ORD(g):
    if g.locator('[data-a=order]').is_disabled():g.select_option('[data-s=to]','المناذرة')
    g.click('[data-a=order]')
er=[];NOM={'n':0}
with P() as p:
    b=p.chromium.launch();x=b.new_context(viewport={'width':390,'height':844},permissions=['geolocation'],geolocation={'latitude':32.0305,'longitude':44.3655});x.route('**/*',serve)
    SH={'نورfFalse':'h2.png','عليmFalse':'h3.png','حيدر <b>fTrue':'h4.png'}
    def page(n):
        g=x.new_page();g.on('pageerror',lambda e:er.append(n+str(e)));g.on('console',lambda m:er.append(n+m.text) if m.type=='error' and 'net::' not in m.text and '404' not in m.text else None);g.add_init_script('window.__n=0;const s0=OscillatorNode.prototype.start;OscillatorNode.prototype.start=function(t){window.__n++;return s0.call(this,t)}');g.goto('https://app.test/');g.wait_for_selector('#auth');g.screenshot(path='h1.png',full_page=True) if n=='c ' else 0;return g
    def reg(g,phone,name,d=None,k='f'):
        g.click('[data-a=reg]')
        if d:g.click('[data-reg=d]')
        elif k=='m':g.click('[data-reg=m]')
        g.fill('#name',name);g.fill('#phone',phone);g.fill('#pass','secret1')
        if d and d[2]=='0':
            g.click('#auth .main');g.wait_for_timeout(100);print('needs photo:',g.inner_text('#toast')) if g.is_visible('#toast') else None
            g.set_input_files('#pic',T+'ph.jpg');g.wait_for_selector('#pic-v img')
        if d:g.fill('#car',d[0]);g.fill('#plate',d[1]);g.select_option('#fem',d[2]);g.fill('#payto',d[3]);g.click('#auth .main');g.wait_for_timeout(100);print('addr required, toast:',g.inner_text('#toast')[:40] if g.is_visible('#toast') else 'native');g.fill('#addr','حي الأمير، يم مدرسة النور');g.click('#auth .main');g.wait_for_timeout(150);print('car photo needed:',g.inner_text('#toast'));g.set_input_files('#cpic',T+'ph.jpg');g.wait_for_selector('#cpic-v img')
        g.click('#auth .main');g.wait_for_selector('[data-a=hi]')
        if f'{name}{k}{bool(d)}' in SH:g.screenshot(path=SH[f'{name}{k}{bool(d)}'],full_page=True)
        g.click('[data-a=hi]')
    w=lambda g,t:g.wait_for_function('t=>document.querySelector("#v").innerText.includes(t)',arg=t,timeout=6000)
    d=page('d ');d.evaluate("()=>Object.defineProperty(navigator,'geolocation',{configurable:true,value:{getCurrentPosition:ok=>ok({coords:{latitude:32.0,longitude:44.33}}),watchPosition:ok=>{window.__cb=ok;return 1},clearWatch(){}}})")
    mv=lambda p:d.evaluate('p=>window.__cb({coords:{latitude:p[0],longitude:p[1]}})',p)
    reg(d,'07705550102','زينب محمد',('سيراتو','نجف 222','1','wallet-0102')) if 0 else None
    d.click('[data-a=reg]');d.click('[data-reg=d]');d.fill('#name','زينب محمد');d.fill('#phone','07705550102');d.fill('#pass','secret1');d.set_input_files('#pic',T+'ph.jpg');d.wait_for_selector('#pic-v img');d.fill('#car','سيراتو');d.fill('#plate','نجف 222');d.set_input_files('#cpic',T+'ph.jpg');d.wait_for_selector('#cpic-v img');d.fill('#addr','حي السعد');d.select_option('#fem','1');d.fill('#payto','wallet-0102');d.click('#auth .main');d.wait_for_selector('[data-a=hi]');d.click('[data-a=hi]');w(d,'مستنداتي')
    a=page('a ');a.evaluate("()=>{const d=JSON.parse(localStorage.db);d['admins/u07705550100']={};localStorage.db=JSON.stringify(d)}");reg(a,'07705550100','المدير');w(a,'لوحة الإدارة');msgs=[];acc=[False];a.on('dialog',lambda q:(msgs.append(q.message),q.accept() if acc[0] else q.dismiss()))
    a.click('[data-ok]');a.wait_for_timeout(400);print('missing ->',msgs,a.locator('[data-ok]').count())
    for k in('lic','reg'):d.set_input_files(f'[data-doc={k}]',T+'ph.jpg');d.wait_for_timeout(500)
    d.screenshot(path='/tmp/p1.png',full_page=True);a.click('[data-sec=car]') if 0 else None
    a.reload();w(a,'لوحة الإدارة');a.wait_for_selector('[data-docs]');a.click('[data-docs]');a.wait_for_selector('.docs img');print('docs',a.locator('.docs img').count());a.screenshot(path='/tmp/p2.png',full_page=True);msgs.clear();a.click('[data-ok]');w(d,'تعليمات السائق');print('complete ->',msgs);d.click('[data-a=on]');w(d,'متاح');d.click('[data-a=fw]');w(d,'النساء بس');d.wait_for_timeout(400)
    m=page('m ');reg(m,'07705550144','علي',k='m');w(m,'إلى وين');m.select_option('[data-s=pay]','c');m.select_option('[data-s=to]','المناذرة');m.wait_for_timeout(300);m.click('[data-a=order]');m.wait_for_timeout(500);print('man:',m.inner_text('#toast')[:40],'| driver sees',d.locator('[data-a=accept]').count())
    # old client without the filter: the driver's phone refuses it by itself
    m.evaluate("()=>{const d=JSON.parse(localStorage.db);delete d['live/u07705550102'].fw;localStorage.db=JSON.stringify(d);dispatchEvent(new Event('storage'))}");m.click('[data-a=order]');m.wait_for_timeout(900);print('auto refuse:',d.locator('[data-a=accept]').count(),m.evaluate("Object.entries(JSON.parse(localStorage.db)).filter(([k])=>k.startsWith('trips/')).map(x=>x[1].status)"))
    c=page('c ');reg(c,'07705550103','نور حسين');w(c,'إلى وين');c.select_option('[data-s=pay]','c');c.select_option('[data-s=to]','المناذرة');c.wait_for_timeout(300);c.click('[data-a=order]');w(d,'طلب جديد');d.click('[data-a=accept]');w(c,'رمز بدء الرحلة');pin=c.inner_text('.pinb b');c.screenshot(path='/tmp/p3.png',full_page=True)
    d.click('[data-step=here]');d.wait_for_selector('#pinf');print('pin on driver screen?',pin in d.inner_text('#v'),'plain start btn',d.locator('[data-step=ride]').count());d.fill('#pinv','0000');d.click('#pinf .main');d.wait_for_timeout(200);print(d.inner_text('#toast')[:30]);d.screenshot(path='/tmp/p4.png',full_page=True)
    c.evaluate("()=>{const d=JSON.parse(localStorage.db),k=Object.keys(d).find(k=>k.startsWith('trips/')&&d[k].status==='here');d[k].to.at=[32.0,44.42];localStorage.db=JSON.stringify(d);dispatchEvent(new Event('storage'))}")
    d.fill('#pinv',pin.translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩')));d.click('#pinf .main');w(c,'بالطريق للوجهة');print('ride started')
    mv([32.0,44.34]);c.wait_for_timeout(900);c.evaluate("()=>{const n=Date.now;Date.now=()=>n()+4*6e4}");mv([32.0001,44.3401]);c.wait_for_timeout(900);print('4 min',c.locator('[data-a=fine]').count());c.evaluate("()=>{const n=Date.now;Date.now=()=>n()+2*6e4}");mv([32.0002,44.3400]);c.wait_for_timeout(900);print('6 min',c.locator('.offy').inner_text()[:40].replace(chr(10),' ') if c.locator('.offy').count() else 'none');c.screenshot(path='/tmp/p5.png',full_page=True)
    c.click('[data-a=fine]');c.wait_for_timeout(300);print('after fine',c.locator('[data-a=fine]').count());print([g.evaluate('document.documentElement.scrollWidth') for g in(a,c,d,m)],er)
