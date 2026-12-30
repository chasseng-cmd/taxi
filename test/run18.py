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
    c.wait_for_timeout(800);print('classes at first',c.locator('[data-kind]').count())
    a.select_option('[data-cls="u07705550101"]','v');a.wait_for_timeout(400);c.select_option('[data-s=to]','المناذرة');c.wait_for_timeout(400);print([x.replace(chr(10),' ') for x in c.locator('.kind').all_inner_texts()])
    c.select_option('[data-s=pay]','c');c.click('[data-a=order]');c.wait_for_timeout(400);print('normal ->',c.inner_text('#toast'))
    c.click('[data-kind=v]');c.wait_for_timeout(200);c.fill('#note','يم جامع الحنانة');c.screenshot(path='k1.png',full_page=True);c.click('[data-a=order]');w(d1,'طلب جديد');d1.wait_for_timeout(300);d1.screenshot(path='k2.png',full_page=True);print('driver:',d1.inner_text('.box').replace(chr(10),' | ')[:260])
    c.click('[data-a=cancel]');w(c,'تم إلغاء الرحلة');w(d1,'تم إلغاء الرحلة');print('cancel in search:',d1.inner_text('.canc').replace(chr(10),' | '));d1.click('[data-a=okn]')
    c.click('[data-kind=v]') if c.locator('[data-kind=v][aria-pressed=false]').count() else 0;ORD(c);w(d1,'طلب جديد');d1.click('[data-a=accept]');w(c,'رمز الرحلة');c.click('[data-a=cancel]');w(d1,'تم إلغاء الرحلة');d1.wait_for_timeout(300);d1.screenshot(path='k3.png');c.screenshot(path='k4.png');print('customer:',c.inner_text('.canc').replace(chr(10),' | '))
    ORD(c);w(d1,'طلب جديد');d1.click('[data-a=reject]');w(c,'ماكو تكسي');print('after reject driver notice:',d1.locator('.canc').count());c.click('[data-a=cancel]');w(c,'إلى وين')
    c.click('#accb');w(c,'إرسال دعوة');c.evaluate("()=>{navigator.share=async d=>{window.__s=d.text}}");c.click('[data-a=invite]');c.wait_for_timeout(150);print(c.evaluate('window.__s'))
    g=page('g ');g.goto('https://app.test/?r=07705550103');g.wait_for_selector('#auth');g.click('[data-a=reg]');print('prefilled',g.input_value('#refp'));g.screenshot(path='k5.png',full_page=True)
    a.fill('[data-kp=v]','1500');a.press('[data-kp=v]','Tab');a.wait_for_timeout(300);c.click('[data-a=back]');c.wait_for_timeout(300);print([x.replace(chr(10),' ') for x in c.locator('.kind').all_inner_texts()]);a.locator('[data-cls]').first.scroll_into_view_if_needed();a.screenshot(path='k6.png')
    print('widths',[g.evaluate('document.documentElement.scrollWidth') for g in(a,c,d1)])
    print('errors',er)
