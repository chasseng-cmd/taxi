from playwright.sync_api import sync_playwright as P
import json
APP='/home/claude/real/app/';T='/home/claude/real/test/'
def serve(r):
    u=r.request.url
    if 'config.js' in u:return r.fulfill(content_type='text/javascript',body='export const firebaseConfig={apiKey:"x"}')
    if 'firebasejs' in u:return r.fulfill(content_type='text/javascript',path=T+'mock.js')
    if 'leaflet.min.js' in u:return r.fulfill(path='/tmp/leaflet.min.js',headers={'access-control-allow-origin':'*','content-type':'text/javascript'})
    if 'leaflet.min.css' in u:return r.fulfill(path='/tmp/leaflet.min.css',headers={'access-control-allow-origin':'*','content-type':'text/css'})
    if 'app.test' in u:
        n=u.split('/')[-1].split('?')[0] or 'index.html';return r.fulfill(path=APP+n) if n in('index.html','app.js','manifest.webmanifest') or 'icon' in n else r.fulfill(status=404)
    if 'tile.openstreetmap' in u:
        import subprocess,hashlib,os
        fn='/tmp/tiles/'+hashlib.md5(u.encode()).hexdigest();os.makedirs('/tmp/tiles',exist_ok=True)
        if not os.path.exists(fn):subprocess.run(['curl','-s','-m','15','-A','taxi-banat-dev-check','-o',fn,u])
        return r.fulfill(path=fn,content_type='image/png') if os.path.exists(fn) else r.abort()
    if 'nominatim' in u and 'reverse' in u:return r.fulfill(json={'name':'شارع الكوفة','address':{'suburb':'حي الأمير' if NOM['n']==0 else 'الغدير'}})
    if 'nominatim' in u:return r.fulfill(json=[{'display_name':'جامعة الكوفة، الكوفة، النجف، العراق','lat':'32.0205','lon':'44.3830'}])
    if 'router.project' in u:return r.fulfill(json={'routes':[{'distance':5740,'duration':660,'geometry':{'coordinates':[[44.3655,32.0305],[44.3601,32.0278],[44.3480,32.0215],[44.3405,32.0177],[44.3376,32.0232],[44.3440,32.0262]]}}]})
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
        if d:g.fill('#car',d[0]);g.fill('#plate',d[1]);g.select_option('#fem',d[2]);g.fill('#payto',d[3])
        g.click('#auth .main');g.wait_for_selector('[data-a=hi]')
        if f'{name}{k}{bool(d)}' in SH:g.screenshot(path=SH[f'{name}{k}{bool(d)}'],full_page=True)
        g.click('[data-a=hi]')
    w=lambda g,t:g.wait_for_function('t=>document.querySelector("#v").innerText.includes(t)',arg=t,timeout=6000)
    d1=page('d1 ');d1.screenshot(path='s0.png');reg(d1,'٠٧٧٠٥٥٥٠١٠١','حيدر <b>',('كورولا صفراء','نجف 111','0',''));w(d1,'بانتظار الموافقة')
    d2=page('d2 ');reg(d2,'07705550102','زينب',('سيراتو','نجف 222','1','wallet-0102'));w(d2,'بانتظار الموافقة')
    a=page('a ');a.evaluate("()=>{const d=JSON.parse(localStorage.db);d['admins/u07705550100']={};localStorage.db=JSON.stringify(d)}");reg(a,'07705550100','المدير');w(a,'لوحة الإدارة')
    a.click('[data-ok]');w(d1,'تعليمات السائق');d1.click('[data-a=on]');w(d1,'متاح')
    DB="JSON.parse(localStorage.db)"
    c=page('c ');reg(c,'07705550103','نور');w(c,'إلى وين');c.click('#accb');w(c,'حسابي');print('invite hidden when 0:',c.locator('[data-a=invite]').count());c.click('[data-a=back]')
    c.wait_for_timeout(1500);print('from:',c.inner_text('.fromline'),'| pin gone',c.locator('.cpin,.stick').count());c.screenshot(path='v1.png',full_page=True);NOM['n']=1
    c.select_option('[data-s=to]','حي القدس');c.wait_for_timeout(1200);print('list ->',c.inner_text('.pr'),c.inner_text('.dist').replace(chr(10),' '))
    print('search gone',c.locator('#pq').count());c.screenshot(path='v3.png',full_page=True)
    c.select_option('[data-s=pay]','c');ORD(c);w(d1,'طلب جديد');c.wait_for_timeout(1500);c.screenshot(path='v4.png',full_page=True);d1.wait_for_timeout(300);d1.click('[data-a=accept]');w(c,'رمز الرحلة');w(c,'مباشر');c.wait_for_timeout(800);x.set_geolocation({'latitude':32.0215,'longitude':44.3480});d1.wait_for_timeout(9500);x.set_geolocation({'latitude':32.0245,'longitude':44.3540});d1.wait_for_timeout(10500);print('live:',c.inner_text('.livebox').replace(chr(10),' '),c.evaluate("Object.entries(JSON.parse(localStorage.db)).filter(([k])=>k.startsWith('trips/')).map(([k,v])=>v.dloc)"));c.evaluate('scrollTo(0,0)');c.wait_for_timeout(300);c.screenshot(path='t1.png');print('phone in trip?',c.evaluate("Object.entries(JSON.parse(localStorage.db)).filter(([k])=>k.startsWith('trips/')).map(([k,v])=>'custPhone' in v)"),'on driver screen?','0103' in d1.inner_text('#v'));c.wait_for_timeout(700);c.screenshot(path='v5.png');d1.wait_for_timeout(600);print(d1.locator('.waze').count());d1.screenshot(path='v6.png')
    d1.click('[data-step]');w(c,'وصل التكسي');c.evaluate('scrollTo(0,0)');c.wait_for_timeout(300);c.screenshot(path='t2.png');d1.evaluate('scrollTo(0,0)');d1.screenshot(path='t3.png',full_page=True);n0=c.evaluate('__n' if False else '0');d1.click('.teal[data-msg]');w(c,'أنا بالباب');print('msg toast',c.inner_text('#toast'));d1.screenshot(path='t3.png',full_page=True)
    for _ in range(2):d1.wait_for_selector('[data-step]');d1.click('[data-step]');d1.wait_for_timeout(250)
    w(c,'الحمد لله');c.click('[data-a=close]');w(c,'إلى وين')
    a.evaluate("()=>{const d=JSON.parse(localStorage.db);d['users/u07705550103'].bal=7000;localStorage.db=JSON.stringify(d);dispatchEvent(new Event('storage'))}");c.reload();w(c,'إلى وين');c.wait_for_timeout(500);c.select_option('[data-s=to]','المناذرة');w(c,'استخدم نقاطي')
    c.click('#accb');c.click('[data-a=cash]');c.fill('#ca','4111 1111 1111 1111');c.click('#cashf .main');c.wait_for_timeout(200);print(c.inner_text('#toast'));c.fill('#cn','9000');c.fill('#ca','wallet 0770');
    print('over max valid?',c.evaluate("document.querySelector('#cashf').checkValidity()"));c.fill('#cn','6000');c.screenshot(path='v7.png',full_page=True);c.click('#cashf .main');w(c,'طلب تحويل')
    w(a,'طلبات استلام الأرباح');a.screenshot(path='v8.png',full_page=True);ms=[];a.on('dialog',lambda q:(ms.append(q.message),q.accept()));a.click('[data-cashok]');a.wait_for_timeout(500);print(ms,a.inner_text('#toast'),c.evaluate(DB+"['users/u07705550103'].bal"),'left',a.locator('[data-cashok]').count());w(c,'١٬٠٠٠ نقطة')
    print('widths',[g.evaluate('document.documentElement.scrollWidth') for g in(a,c,d1)])
    print('errors',er)
