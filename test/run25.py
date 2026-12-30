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
    d1=page('d1 ');reg(d1,'07705550101','حيدر كاظم',('كورولا صفراء','نجف ١١١٢٢','0',''));w(d1,'بانتظار الموافقة')
    a=page('a ');a.evaluate("()=>{const d=JSON.parse(localStorage.db);d['admins/u07705550100']={};localStorage.db=JSON.stringify(d)}");reg(a,'07705550100','المدير');w(a,'لوحة الإدارة')
    a.on('dialog',lambda d:d.accept());a.on('dialog',lambda d:print('ASK',d.message)) if 0 else 0;a.click('[data-ok]');w(d1,'تعليمات السائق');d1.click('[data-a=on]');w(d1,'متاح')
    a.click('[data-sec=set]');a.fill('[data-ct=wa]','07801234567');a.press('[data-ct=wa]','Tab');a.wait_for_timeout(300);a.click('[data-sec=reg]');a.wait_for_timeout(300);
    c=page('c ');c.click('[data-a=reg]');c.fill('#name','وهمي');c.fill('#phone','07701111111');c.fill('#pass','secret1');c.click('#auth .main');c.wait_for_timeout(150);print('fake:',c.inner_text('#toast'));c.click('[data-a=reg]');reg(c,'07705550103','نور حسين');w(c,'إلى وين');c.screenshot(path='/tmp/v3.png',full_page=True);c.select_option('[data-s=to]','المناذرة');c.wait_for_timeout(300);c.click('[data-a=order]');w(c,'توثيق رقم');print(c.inner_text('#toast'));print(c.get_attribute('[data-ver]','href')[:60]);code=c.inner_text('.box.need b')
    c.evaluate("document.querySelector('[data-ver]').addEventListener('click',e=>e.preventDefault())");c.click('[data-ver]');w(a,'توثيق الأرقام');print('code same',code in a.inner_text('#v'),a.get_attribute('.box a.teal[href*="wa.me"]','href'));a.screenshot(path='/tmp/v1.png',full_page=True)
    a.click('[data-verok]');w(c,'رقمك موثق');c.click('[data-a=back]');m=page('m ');reg(m,'07705550104','علي حسن',None,'m');w(m,'إلى وين')
    a.click('[data-a=users]');w(a,'علي حسن');a.click('[data-ned="uu07705550103"]');a.wait_for_selector('[data-note]');a.fill('[data-note]','زبونة ملتزمة بالموعد');a.click('.ner button');a.wait_for_timeout(500);print('note',a.inner_text('[data-ned="uu07705550103"]'),a.locator('.ner').count());m.click('[data-a=acc]') if m.locator('[data-a=acc]').count() else m.click('#accb');m.click('[data-a=idea]');m.fill('#itext','أريد تضيفون حي الوفاء للقائمة');m.locator('#v button.main').first.click();a.wait_for_timeout(600);a.evaluate("document.querySelector('#toast').style.display='none'");a.locator('#sec-reg').screenshot(path='/tmp/p1.png');print('rows',a.locator('#ulist tbody tr').count(),'del btns',a.locator('#ulist [data-pdel]').count(),'admin self',a.locator('[data-pdel="u07705550100"]').count())
    a.evaluate("navigator.share=undefined");a.click('#sec-reg [data-pdf=usr]');a.wait_for_timeout(2500);print('pdf',a.locator('#sec-reg').inner_text()[-140:].replace(chr(10),' | '));a.click('[data-uoff="u07705550103"]');w(c,'حسابك موقوف');print('suspended:',c.inner_text('#v')[:60].replace(chr(10),' | '));print('ver cleared',c.evaluate("JSON.parse(localStorage.db)['users/u07705550103']"))
    a.click('[data-uon="u07705550103"]');w(c,'إلى وين');print('back');c.select_option('[data-s=to]','المناذرة');c.select_option('[data-s=pay]','c');c.click('[data-a=order]');w(d1,'طلب جديد');a.click('[data-pdel="u07705550103"]');a.wait_for_timeout(300);print('active:',a.inner_text('#toast'));c.click('[data-a=cancel]');c.wait_for_timeout(500)
    a.click('[data-pdel="u07705550103"]');w(c,'ما عندك حساب');print('customer deleted, rows',a.locator('#ulist tbody tr').count(),c.evaluate("Object.keys(JSON.parse(localStorage.db)).filter(k=>k.includes('0103'))"))
    a.click('[data-sec=idea]');a.wait_for_timeout(300);a.locator('#sec-idea').screenshot(path='/tmp/p3.png');a.click('[data-sec=drv]');a.wait_for_timeout(300);a.locator('#sec-drv').screenshot(path='/tmp/p2.png');a.click('#sec-drv [data-stop]');w(d1,'موقوف');print('driver stopped');a.click('#sec-drv [data-ok]');w(d1,'تعليمات السائق');a.click('#sec-drv [data-drow]');a.wait_for_timeout(200);print('card',a.locator('.dcard:visible').count())
    a.click('#sec-drv [data-pdel]');w(d1,'ما عندك حساب');print('driver deleted',a.evaluate("Object.keys(JSON.parse(localStorage.db)).filter(k=>k.includes('0101'))"),a.inner_text('#toast'));d1.click('[data-a=again2]');d1.wait_for_selector('#name')
    print([g.evaluate('document.documentElement.scrollWidth') for g in(a,c,m)],er)
    x.unroute_all(behavior='ignoreErrors')