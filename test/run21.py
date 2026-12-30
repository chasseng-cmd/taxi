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
    a.on('dialog',lambda d:d.accept());a.click('[data-ok]');w(d1,'تعليمات السايق');d1.click('[data-a=on]');w(d1,'متاح')
    a.click('[data-sec=prize]')
    for k,v in(('whN','1'),('whK','100'),('whR','0'),('whG','0'),('vipP','5000')):
        a.fill(f'[data-rate={k}]',v);a.press(f'[data-rate={k}]','Tab');a.wait_for_timeout(250)
        if k=='whK':print('sum guard:',a.inner_text('#toast'))
    for k,v in(('whR','0'),('whG','0'),('whK','100')):a.fill(f'[data-rate={k}]',v);a.press(f'[data-rate={k}]','Tab');a.wait_for_timeout(250)
    a.screenshot(path='w1.png',full_page=True)
    c=page('c ');reg(c,'07705550103','نور حسين');w(c,'إلى وين');f=page('f ');reg(f,'07705550104','سارة');w(f,'إلى وين')
    c.screenshot(path='w0.png',full_page=True)
    def ride(n):
        c.select_option('[data-s=pay]','c');c.select_option('[data-s=to]','المناذرة');c.wait_for_timeout(250);c.click('[data-a=order]');w(d1,'طلب جديد');d1.click('[data-a=accept]');w(c,'رمز الرحلة');d1.click('[data-step=here]');d1.click('[data-step=ride]');w(c,'بالطريق للوجهة');c.wait_for_timeout(500)
        if n:
            for p in([32.0,44.33],[32.02,44.30],[32.03,44.29]):
                c.evaluate("p=>{const d=JSON.parse(localStorage.db);const k=Object.keys(d).find(k=>k.startsWith('trips/')&&d[k].status==='ride');d[k].dloc=p;if(!d[k].to.at)d[k].to.at=[31.93,44.47];localStorage.db=JSON.stringify(d);dispatchEvent(new Event('storage'))}",p);c.wait_for_timeout(700)
            print('off alert',c.locator('.offb').count(),'chevrons',c.locator('.chv').count(),'arrow',c.evaluate("document.querySelector('.hd')?.style.transform"));c.wait_for_timeout(2500);c.screenshot(path='w2.png',full_page=True)
        d1.click('[data-step=done]');w(c,'الحمد لله');c.click('[data-a=close]');w(c,'إلى وين')
    ride(1);w(d1,'استلام الأجرة');d1.screenshot(path='w3.png',full_page=True);d1.click('[data-paid]');w(d1,'✓ استلمت');ride(0)
    for g,n in((c,'c'),(d1,'d')):
        g.locator('[data-a=wheel]').first.click();w(g,'لف الدولاب');g.click('[data-a=spin]');g.wait_for_timeout(5300);g.screenshot(path=f'w4{n}.png',full_page=True);print(n,g.inner_text('#v .box')[:60].replace(chr(10),' '));g.click('[data-a=back]');g.locator('[data-a=wheel]').first.click();g.wait_for_timeout(300);g.click('[data-a=wclaim]');w(g,'وصلت الإدارة')
    w(a,'جوائز الدولاب');a.screenshot(path='w5.png',full_page=True)
    for _ in 'xx':a.locator('[data-whok]').first.click();a.wait_for_timeout(500);print(a.inner_text('#toast'))
    D=lambda k:c.evaluate("k=>JSON.parse(localStorage.db)[k]",k)
    print('cust',D('users/u07705550103'));print('drv',D('users/u07705550101').get('bal'));c.wait_for_timeout(300);print('second spin?',c.locator('[data-a=spin]:enabled').count())
    # forged prize
    c.evaluate("()=>{const d=JSON.parse(localStorage.db);d['support/u07705550103'].msgs.push({w:'u',t:'🎡 ربح الدولاب: رحلة مجانية، سحب 2.',k:Date.now()});d['users/u07705550103'].spun=2;d['users/u07705550103'].bal=9000;localStorage.db=JSON.stringify(d);dispatchEvent(new Event('storage'))}");w(a,'سحب 2');a.click('[data-whok]');a.wait_for_timeout(400);print('forged:',a.inner_text('#toast'),D('users/u07705550103')['bal']);a.click('[data-whno]');a.wait_for_timeout(300)
    c.reload();w(c,'إلى وين');c.click('#accb');w(c,'مبروك! ربحت دعوة');c.screenshot(path='w6.png',full_page=True);c.click('[data-a=vip]');w(a,'طلبات دعوة');a.click('[data-vpok]');w(c,'ترجع تنفتح')
    c.click('[data-a=treat]');c.fill('#tp','07705550104');c.click('#treatf .main');w(c,'انحفظت الهدية');c.wait_for_timeout(300);c.screenshot(path='w7.png',full_page=True);print('after gift',D('users/u07705550103')['bal']);w(f,'أهداك رحلة');f.screenshot(path='w8.png',full_page=True);f.locator('[data-gin]').first.click();f.wait_for_timeout(400);print('friend',D('users/u07705550104').get('bal'),f.locator('[data-gin]').count());w(c,'استلمها')
    c.click('[data-a=back]');c.click('[data-a=useride]');w(c,'إلى وين');c.select_option('[data-s=to]','المناذرة');w(c,'انخصم')
    print('widths',[g.evaluate('document.documentElement.scrollWidth') for g in(a,c,d1,f)]);print('errors',er)
