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
    if 'nominatim' in u and '/search' in u:return r.fulfill(json=[] if '%D9%84%D8%A7%D9%8A' in u else [{'name':'حي ميسان','display_name':'حي ميسان، الكوفة، النجف، العراق','lat':'32.03','lon':'44.39'}])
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
    d1=page('d1 ');reg(d1,'07705550101','حيدر كاظم',('كورولا صفراء','نجف ١١١٢٢','0',''));w(d1,'بانتظار الموافقة')
    a=page('a ');a.evaluate("()=>{const d=JSON.parse(localStorage.db);d['admins/u07705550100']={};localStorage.db=JSON.stringify(d)}");reg(a,'07705550100','المدير');w(a,'لوحة الإدارة')
    a.on('dialog',lambda d:(print('CONFIRM',d.message),d.accept()))
    a.click('[data-ok]');w(d1,'تعليمات السائق');d1.click('[data-a=on]');w(d1,'متاح')
    a.click('[data-sec=net]')
    for k,v in(('ref','1000'),('loyN','2'),('loyV','3000'),('wd','1000')):a.fill(f'[data-rate={k}]',v);a.press(f'[data-rate={k}]','Tab');a.wait_for_timeout(250)
    a.click('[data-neton]');a.click('[data-sec=set]');a.fill('[data-soc=fb]','taxi.banat');a.press('[data-soc=fb]','Tab');a.wait_for_timeout(200);a.fill('[data-soc=ig]','taxibanat');a.press('[data-soc=ig]','Tab');a.wait_for_timeout(300)
    c=page('c ');c.click('[data-a=reg]');c.fill('#name','نور حسين');c.fill('#phone','07705550103');c.fill('#pass','secret1');c.fill('#rwal','zain-0103');c.screenshot(path='o0.png',full_page=True);c.click('#auth .main');c.click('[data-a=hi]');w(c,'إلى وين')
    # typed place
    c.click('[data-qk=to]');c.fill('#pq','غدير');c.press('#pq','Enter');c.wait_for_timeout(400);print('typed 1:',c.locator('[data-qp]').all_inner_texts());c.screenshot(path='o1.png',full_page=True);c.click('[data-qp="0"]');c.wait_for_timeout(500);print(c.input_value('[data-s=to]'),c.inner_text('.fromline'))
    c.click('[data-qk=to]');c.fill('#pq','حي ميسان');c.press('#pq','Enter');c.wait_for_timeout(400);print('typed 2:',c.locator('[data-qp]').all_inner_texts());c.locator('[data-qp]').last.click();c.wait_for_timeout(500);print('dest line:',[x for x in c.inner_text('#v').split(chr(10)) if 'الوصول' in x])
    c.click('[data-qk=to]');c.fill('#pq','لاي مكان');c.press('#pq','Enter');c.wait_for_timeout(400);print('typed 3:',c.inner_text('#v .box')[:160].replace(chr(10),' '),'| note',c.input_value('#note'));c.click('[data-a=qoff]')
    c.select_option('[data-s=pay]','c');d1.wait_for_timeout(300)
    for i in range(2):
        c.select_option('[data-s=to]','المناذرة');c.wait_for_timeout(200);c.click('[data-a=order]');w(d1,'طلب جديد');d1.click('[data-a=accept]');w(c,'رمز الرحلة')
        c.click('[data-a=chat]');c.fill('#ttext',f'وينك {i}');c.press('#ttext','Enter');w(d1,'جديدة');d1.click('[data-a=chat]');d1.fill('#ttext','بالطريق دقيقتين');d1.press('#ttext','Enter');w(c,'دقيقتين')
        if i==0:
            a.click('[data-sec=msg]');a.click('[data-fold=t]');a.click('[data-tc]');w(a,'وينك');a.click('[data-wipe]');a.wait_for_timeout(150);print('live wipe:',a.inner_text('#toast'));a.click('[data-a=tback]');a.click('[data-sec=msg]')
        d1.click('[data-step=here]');d1.click('[data-step=ride]');d1.click('[data-step=done]');w(c,'الحمد لله');c.click('[data-a=close]');w(c,'إلى وين')
    c.click('#accb');w(c,'رحلتي المجانية');c.screenshot(path='o2.png',full_page=True);c.click('[data-a=gift]');w(c,'وصل طلبك');w(a,'طلبات الرحلة المجانية');a.click('[data-giftok]');w(c,'٣٬٠٠٠ نقطة');c.wait_for_timeout(300);print('gift again?',c.locator('[data-a=gift]').count())
    c.click('[data-a=cash]');print('prefill',c.input_value('#ca'));c.fill('#cn','2000');c.select_option('#cm','s');print('hidden acct',not c.is_visible('#ca'));c.click('#cashf .main');w(a,'ما عنده ماستر');a.screenshot(path='o3.png',full_page=True);a.click('[data-cashok]');w(c,'١٬٠٠٠ نقطة');c.click('[data-a=log]');w(c,'سجل نقاطي');c.wait_for_timeout(300);c.screenshot(path='o4.png',full_page=True);print(c.inner_text('#v .box').replace(chr(10),' | '))
    c.click('[data-a=back]');c.evaluate("()=>{navigator.share=async d=>{window.__s=d.text}}");c.locator('[data-a=invite]').first.click();c.wait_for_timeout(150);print(c.evaluate('window.__s'));c.click('[data-a=about]');c.screenshot(path='o5.png',full_page=True)
    d1.click('#accb');w(d1,'محفظتي');d1.fill('#wal','master-acc-55');d1.click('#walf button');w(d1,'محفظتي');d1.wait_for_timeout(300);print('drv payTo',d1.evaluate("JSON.parse(localStorage.db)['drivers/u07705550101'].payTo"));d1.screenshot(path='o6.png',full_page=True)
    a.click('[data-sec=drv]');a.screenshot(path='o7.png',full_page=True);a.click('[data-drow]');a.wait_for_timeout(200);print('card',a.locator('.dcard:visible').count())
    a.click('[data-sec=msg]');a.click('[data-fold=t]');a.click('[data-fold=t]') if a.locator('[data-tc]:visible').count()==0 else 0;a.wait_for_timeout(300);a.screenshot(path='o8.png',full_page=True);n=a.locator('[data-tc]').count();a.locator('[data-tc]').first.click();w(a,'وينك');a.click('[data-pchat]');a.wait_for_selector('[data-a=shchat]')
    with a.expect_download() as f:a.locator('[data-a=shchat] + a').click()
    f.value.save_as('chat.pdf');a.screenshot(path='o9.png',full_page=True);a.click('[data-wipe]');a.wait_for_timeout(400);print('trip chats',n,'->',a.locator('[data-tc]').count())
    a.click('[data-fold=c]');a.locator('[data-sup]:visible').first.click();w(a,'مراسلة');a.click('[data-pchat]');a.wait_for_selector('[data-a=shchat]');a.click('[data-wipe]');a.wait_for_timeout(400);print('support left',a.locator('[data-sup]').count())
    print('widths',[g.evaluate('document.documentElement.scrollWidth') for g in(a,c,d1)]);print('errors',er)
