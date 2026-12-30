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
        n=u.split('/')[-1].split('?')[0] or 'index.html';return r.fulfill(path=APP+n) if n in('index.html','app.js','report.js','manifest.webmanifest') or 'icon' in n else r.fulfill(status=404)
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
        if d:g.fill('#car',d[0]);g.fill('#plate',d[1]);g.select_option('#fem',d[2]);g.fill('#payto',d[3]);g.click('#auth .main');g.wait_for_timeout(100);print('addr required, toast:',g.inner_text('#toast')[:40] if g.is_visible('#toast') else 'native');g.fill('#addr','حي الأمير، يم مدرسة النور');g.click('#auth .main');g.wait_for_timeout(150);print('car photo needed:',g.inner_text('#toast'));g.set_input_files('#cpic',T+'ph.jpg');g.wait_for_selector('#cpic-v img')
        g.click('#auth .main');g.wait_for_selector('[data-a=hi]')
        if f'{name}{k}{bool(d)}' in SH:g.screenshot(path=SH[f'{name}{k}{bool(d)}'],full_page=True)
        g.click('[data-a=hi]')
    w=lambda g,t:g.wait_for_function('t=>document.querySelector("#v").innerText.includes(t)',arg=t,timeout=6000)
    d1=page('d1 ');reg(d1,'07705550101','حيدر كاظم',('كورولا صفراء','نجف ١١١٢٢','0','wallet-0101'));w(d1,'بانتظار الموافقة')
    a=page('a ');a.evaluate("()=>{const d=JSON.parse(localStorage.db);d['admins/u07705550100']={};localStorage.db=JSON.stringify(d)}");reg(a,'07705550100','المدير');w(a,'لوحة الإدارة')
    a.screenshot(path='n1.png',full_page=True);print('hidden secs',a.locator('.asec:visible').count())
    a.click('[data-ok]');w(d1,'تعليمات السائق');d1.click('[data-a=on]');w(d1,'متاح')
    c=page('c ');reg(c,'07705550103','نور حسين');w(c,'إلى وين')
    c.click('#accb');w(c,'محفظتي');c.fill('#wal','4111 1111 1111 1111');c.click('#walf button');c.wait_for_timeout(150);print('card:',c.inner_text('#toast'));c.fill('#wal','zain-07705550103');c.click('#walf button');c.wait_for_timeout(300);print('wallet',c.input_value('#wal'));c.screenshot(path='n2.png',full_page=True)
    c.click('[data-a=idea]');c.click('[data-idea=p]');c.fill('#itext','السعر <b>عالي</b> بحي الغدير');c.screenshot(path='n3.png',full_page=True);c.click('#ideaf .main');w(c,'حسابي')
    c.click('[data-a=about]');c.screenshot(path='n4.png',full_page=True);c.click('[data-a=back]');c.click('[data-a=back]')
    d1.click('#accb');w(d1,'محفظتي');d1.click('[data-a=idea]');d1.fill('#itext','ضيفوا حي النصر');d1.click('#ideaf .main');w(d1,'حسابي');d1.click('[data-a=back]')
    ORD(c);w(d1,'طلب جديد');d1.click('[data-a=accept]');w(c,'رمز الرحلة');print('chat hidden',c.locator('#ttext').count(),d1.locator('#ttext').count())
    c.screenshot(path='n5.png',full_page=True);c.click('[data-a=chat]');c.fill('#ttext','وينك');c.press('#ttext','Enter');w(d1,'(١ جديدة)');d1.click('[data-a=chat]');w(d1,'وينك');print('badge cleared','جديدة' in d1.inner_text('#v'))
    d1.click('[data-step=here]');d1.click('[data-step=ride]');d1.click('[data-step=done]');w(c,'الدفع')
    a.evaluate("""()=>{const d=JSON.parse(localStorage.db),k=Object.keys(d).find(k=>k.startsWith('trips/')),t=d[k];for(let i=0;i<70;i++)d['trips/x'+i]={...t,code:String(1000+i),status:i%7?'closed':'cancel',fare:3000+i*250,note:i%5?'':'قرب جامع الحنانة مقابل صيدلية الشفاء بالشارع العام',created:{__t:Date.now()-i*5*3600e3}};localStorage.db=JSON.stringify(d);dispatchEvent(new Event('storage'))}""")
    a.click('[data-sec=rep]');a.wait_for_timeout(500);print('day:',a.inner_text('.mid'),'|',a.locator('#sec-rep tbody tr').count(),a.inner_text('#sec-rep tbody tr').replace(chr(10),' ').replace(chr(9),' | '));a.screenshot(path='n6.png',full_page=True)
    a.click('[data-rmove="-1"]');a.wait_for_timeout(300);print('prev:',a.inner_text('.mid'),a.locator('#sec-rep tbody tr').count())
    a.click('[data-rep=w]');a.wait_for_timeout(300);print('week:',a.inner_text('.mid'),a.locator('#sec-rep tbody tr').count())
    a.click('[data-rep=m]');a.wait_for_timeout(300);print('month:',a.inner_text('.mid'),a.locator('#sec-rep tbody tr').count())
    def dl(k,n):
        a.click(f'[data-pdf={k}]');a.wait_for_selector(f'[data-a=sh{k}]',timeout=15000)
        with a.expect_download() as f:a.locator(f'[data-a=sh{k}] + a').click()
        f.value.save_as(n);print(f.value.suggested_filename)
    dl('rep','rep.pdf');a.click('[data-sec=drv]');dl('drv','drv.pdf');a.click('[data-a=full]');a.click('[data-zoom]');0;print('zoom',a.is_visible('#zoom img'));a.click('#zoom');a.screenshot(path='n7.png',full_page=True)
    a.click('[data-sec=reg]');a.wait_for_timeout(300);dl('usr','usr.pdf');print(a.inner_text('#sec-reg tbody').replace(chr(9),' | '));a.click('[data-sec=idea]');a.wait_for_timeout(200);print(a.inner_text('#sec-idea').replace(chr(10),' | '));a.screenshot(path='n8.png',full_page=True)
    print('widths',[g.evaluate('document.documentElement.scrollWidth') for g in(a,c,d1)]);print('errors',er)
