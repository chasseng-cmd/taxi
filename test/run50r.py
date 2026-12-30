from playwright.sync_api import sync_playwright as P
import json
APP='/home/claude/real/app/';T='/home/claude/real/test/'
def serve(r):
    u=r.request.url
    if 'config.js' in u:return r.fulfill(content_type='text/javascript',body='export const firebaseConfig={apiKey:"x"}')
    if 'firebasejs' in u:return r.fulfill(path=T+'mockr.js',headers={'access-control-allow-origin':'*','content-type':'text/javascript'})
    if 'app.test' in u and 'rules.mjs' in u:return r.fulfill(path='/home/claude/real/rules/rules.mjs',headers={'access-control-allow-origin':'*','content-type':'text/javascript'})
    if 'rules.txt' in u:return r.fulfill(headers={'access-control-allow-origin':'*','content-type':'text/plain'},path=APP+'firestore.rules')
    if 'leaflet.min.js' in u:return r.fulfill(path='/tmp/leaflet.min.js',headers={'access-control-allow-origin':'*','content-type':'text/javascript'})
    if 'leaflet.min.css' in u:return r.fulfill(path='/tmp/leaflet.min.css',headers={'access-control-allow-origin':'*','content-type':'text/css'})
    if 'app.test' in u:
        n=u.split('/')[-1].split('?')[0] or 'index.html';return r.fulfill(path=APP+n) if n in('index.html','app.js','cards.js','qr.png','report.js','map.js','manifest.webmanifest') or 'icon' in n else r.fulfill(status=404)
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
    a.on('dialog',lambda d:d.accept());a.on('dialog',lambda d:print('ASK',d.message)) if 0 else 0;a.locator('[data-sec=wait]').last.click();a.wait_for_timeout(200);a.click('[data-ok]');w(d1,'تعليمات السايق');d1.click('[data-a=on]');w(d1,'متاح')
    a.click('[data-nav=hub]');a.click('.mg [data-sec=set]');a.fill('[data-ct=wa]','07801234567');a.press('[data-ct=wa]','Tab');a.wait_for_timeout(300);a.click('[data-nav=hub]');a.click('.mg [data-sec=reg]');a.wait_for_timeout(300);
    c=page('c ');c.click('[data-a=reg]');c.fill('#name','وهمي');c.fill('#phone','07701111111');c.fill('#pass','secret1');c.click('#auth .main');c.wait_for_timeout(150);print('fake:',c.inner_text('#toast'));c.click('[data-a=reg]');reg(c,'07705550103','نور حسين');w(c,'إلى وين');c.screenshot(path='/tmp/v3.png',full_page=True);c.select_option('[data-s=to]','المناذرة');c.wait_for_timeout(300);c.click('[data-a=order]');w(c,'توثيق رقم');print(c.inner_text('#toast'));print(c.get_attribute('[data-ver]','href')[:60]);code=c.inner_text('.box.need b')
    a.click('[data-nav=hub]');a.locator('[data-sec=wait]').last.click();c.evaluate("document.querySelector('[data-ver]').addEventListener('click',e=>e.preventDefault())");c.click('[data-ver]');w(a,'توثيق الأرقام');print('code same',code in a.inner_text('#v'),a.get_attribute('.box a.teal[href*="wa.me"]','href'));a.screenshot(path='/tmp/v1.png',full_page=True)
    a.click('[data-verok]');w(c,'رقمك موثق');DB="JSON.parse(localStorage.db)"
    a.evaluate("()=>{const d=JSON.parse(localStorage.db),U=(p,n,r,g,x)=>d['users/u'+p]={name:n,phone:p,role:r,g,ver:p,bal:0,...x};U('07705550111','سارة علي','c','f',{});U('07705550112','أحمد جاسم','c','m',{ref:'07705550111',refS:'ok'});U('07705550113','مهدي كريم','d','m',{});d['users/u07705550103'].ref='07705550112';d['users/u07705550103'].refS='wait';d['users/u07705550101'].ref='u07705550113';d['users/u07705550101'].refS='wait';d['config/main']={...d['config/main'],payTo:'wallet-admin'};localStorage.db=JSON.stringify(d);dispatchEvent(new Event('storage'))}")
    a.click('[data-nav=hub]');a.click('[data-a=cron]');a.wait_for_timeout(900);a.click('.mg [data-sec=net]');a.wait_for_timeout(300);print('cfg',a.evaluate(DB+"['config/main']")['rate'],a.evaluate(DB+"['drivers/u07705550101'].cr"));a.locator('#sec-net').screenshot(path='/tmp/q1.png')
    w(d1,'رصيدك');d1.screenshot(path='/tmp/q2.png',full_page=True)
    def ride(pay='c'):
        c.wait_for_timeout(300)
        if c.locator('[data-nav=home]').is_visible():c.click('[data-nav=home]')
        c.select_option('[data-s=to]','المناذرة');c.select_option('[data-s=pay]',pay);c.click('[data-a=order]')
        c.wait_for_timeout(600);print('ord',c.inner_text('#toast'),'/',c.inner_text('#v')[:90].replace(chr(10),' '),'/',d1.inner_text('#v')[:60].replace(chr(10),' '),er)
        if not d1.locator('[data-a=accept]').count():d1.wait_for_selector('[data-a=accept]',timeout=8000)
        d1.click('[data-a=accept]');d1.wait_for_selector('[data-step=here]');d1.click('[data-step=here]');w(c,'رمز بدء');pin=c.inner_text('.pinb b');d1.fill('#pinv',pin);d1.click('#pinf .main');d1.click('[data-step=done]');d1.wait_for_timeout(250);print('toast',d1.inner_text('#toast'));w(c,'الحمد لله');a.wait_for_timeout(700);c.click('[data-a=close]');a.wait_for_timeout(500);[(d1.click('[data-a=off]'),d1.wait_for_timeout(150),d1.click('[data-a=on]'),d1.wait_for_timeout(300)) for _ in (1,) if d1.locator('[data-a=off]').count()]
    if d1.locator('[data-a=on]').count():d1.click('[data-a=on]')
    H=lambda *G:[g.evaluate("document.querySelector('#toast').style.display='none'") for g in G]
    n=0
    def shot(g,name,full=True):
        H(g);g.wait_for_timeout(250);g.evaluate("document.querySelector('#nav').style.position='static'") if full else 0;g.screenshot(path='/tmp/n-'+name+'.png',full_page=full);g.evaluate("document.querySelector('#nav').style.position=''") if full else 0
    ride();c.wait_for_timeout(300)
    print('trip nav',c.evaluate("document.querySelector('#nav').hidden"))
    ev="dispatchEvent(new Event('storage'))"
    a.evaluate("()=>{const d=JSON.parse(localStorage.db);const x=d['drivers/u07705550101'];x.cr=8000;d['users/u07705550101'].bal=3000;d['drivers/u07705550113']={...x,name:'مهدي كريم',phone:'07705550113',cr:1000,ok:1};d['users/u07705550103'].bal=0;localStorage.db=JSON.stringify(d);"+ev+"}")
    D=lambda k,f:a.evaluate(f"JSON.parse(localStorage.db)['{k}'].{f}")
    ev="dispatchEvent(new Event('storage'))"
    D=lambda k,f:a.evaluate(f"JSON.parse(localStorage.db)['{k}'].{f}")
    TT=lambda g:g.inner_text('#toast')
    c.on('dialog',lambda q:q.accept());d1.on('dialog',lambda q:q.accept('5000') if q.type=='prompt' else q.accept())
    hub=lambda sec:(a.click('[data-nav=hub]'),a.wait_for_timeout(150),a.locator(f'#v [data-sec={sec}]').last.click(),a.wait_for_timeout(300))
    # payment methods
    hub('pay');a.fill('#pyn','زين كاش');a.fill('#pya','07801234567');a.click('#payf button');a.wait_for_timeout(300);print(TT(a));shot(a,'r_pay')
    # ad + offer
    hub('promo');a.click('[data-pnew=ad]');a.fill('#pt','خصم ١٠٪ بمطعم مثال');a.fill('#ps','لزباين التطبيق');a.select_option('#pi','tools-kitchen-2');a.select_option('#pgo','rew');shot(a,'r_adf');a.click('#prf .main');a.wait_for_timeout(500);print(TT(a))
    a.click('[data-pnew=ad]');a.fill('#pt','مكان إعلانك هنا');a.select_option('#pcl','1');a.click('#prf .main');a.wait_for_timeout(400)
    for t,sh,ca,p,sp in(('وجبة طعام لشخص','مطعم مثال','مطاعم',2000,''),('رسم حناء','صالون مثال','مكياج ورسم',500,'07705550101'),('خصم ١٥٪ على التحاليل','مختبر مثال','مختبرات',9000,'')):
        a.click('[data-pnew=of]');a.fill('#pt',t);a.fill('#psh',sh);a.select_option('#pca',ca);a.fill('#ppt',str(p));a.fill('#psp',sp)
        if p==500:a.click('[data-pfp]');a.wait_for_timeout(500);a.screenshot(path='/tmp/n-r_pk.png');a.click('#pkok');a.wait_for_timeout(200);print('kept',a.input_value('#pt'),a.inner_text('[data-pfp]'))
        a.click('#prf .main');a.wait_for_timeout(400)
    a.fill('#catn','رياضة');a.select_option('#cati','barbell');a.click('#catf button');a.wait_for_timeout(300);print(TT(a),er);shot(a,'r_promo')
    # customer
    a.evaluate("()=>{const d=JSON.parse(localStorage.db);d['users/u07705550103'].bal=3000;localStorage.removeItem('promo');localStorage.db=JSON.stringify(d);"+ev+"}")
    c.reload();c.wait_for_timeout(1500);print('ban',c.is_visible('#ban'));shot(c,'r_home',False);c.bring_to_front();c.evaluate('scrollTo(0,0)');c.wait_for_timeout(6300);print('slid',c.evaluate("document.querySelector('.bns').scrollLeft"))
    c.click('[data-nav=rew]');c.wait_for_timeout(300);shot(c,'r_rew');print('ban on rew',c.is_visible('#ban'))
    c.locator('[data-red]').first.click();c.wait_for_timeout(500);print(TT(c),D('users/u07705550103','bal'));c.click('[data-rc=""]');c.locator('[data-red]').nth(1).click();c.wait_for_timeout(500);print(TT(c),D('users/u07705550103','bal'));shot(c,'r_mine')
    code=a.evaluate("Object.entries(JSON.parse(localStorage.db)).filter(([k,v])=>k.startsWith('vouch/')&&v.sm)[0][1].code")
    d1.evaluate("localStorage.removeItem('promo')");d1.reload();d1.wait_for_timeout(1500);d1.click('[data-nav=acc]');d1.wait_for_timeout(300);d1.click('[data-pg=shop]');d1.fill('#shc','000000');d1.click('#shf .main');d1.wait_for_timeout(200);print(TT(d1));d1.fill('#shc',code);d1.click('#shf .main');d1.wait_for_timeout(300);d1.click('[data-vuse]');d1.wait_for_timeout(500);shot(d1,'r_shop');print(TT(d1),d1.locator('[data-vuse]').count())
    hub('promo');a.wait_for_timeout(300);a.click('[data-vback]');a.wait_for_timeout(500);print(TT(a),D('users/u07705550103','bal'))
    # wallet
    c.click('[data-nav=acc]');c.wait_for_timeout(200);c.click('.tg [data-pg=wal]');c.wait_for_timeout(300);shot(c,'r_wal');c.click('[data-pg=top]');c.wait_for_timeout(200);c.locator('[data-tpm]').last.click();c.wait_for_timeout(200);shot(c,'r_top');c.click('[data-tops]');c.wait_for_timeout(500);print(TT(c))
    hub('crq');shot(a,'r_crq');a.click('[data-crok]');a.wait_for_timeout(500);print(TT(a),'cb',D('users/u07705550103','cb'))
    cr0=D('drivers/u07705550101','cr');d1.click('[data-nav=home]');d1.wait_for_timeout(300)
    if d1.locator('[data-a=on]').count():d1.click('[data-a=on]')
    d1.wait_for_timeout(600);c.click('[data-nav=home]');c.wait_for_timeout(300);c.select_option('[data-s=to]','المناذرة');c.select_option('[data-s=pay]','w');c.wait_for_timeout(300);shot(c,'r_ord');c.click('[data-a=order]');c.wait_for_timeout(700);print('after order cb',D('users/u07705550103','cb'),TT(c));c.click('[data-a=cancel]');c.wait_for_timeout(600);print('cancel cb',D('users/u07705550103','cb'))
    c.select_option('[data-s=to]','المناذرة');c.select_option('[data-s=pay]','w');c.click('[data-a=order]');c.wait_for_timeout(700);shot(d1,'r_dn');d1.click('[data-a=accept]');d1.wait_for_timeout(500);d1.click('.main[data-step]');d1.wait_for_timeout(400);pin=c.inner_text('.pinb b');d1.fill('#pinv',pin);d1.click('#pinf .main');d1.wait_for_timeout(500);d1.click('.main[data-step]');d1.wait_for_timeout(700);print('done:',TT(d1),cr0,'->',D('drivers/u07705550101','cr'),'cb',D('users/u07705550103','cb'));c.wait_for_timeout(300);shot(c,'r_done');c.click('[data-a=close]');c.wait_for_timeout(300)
    # withdraw both
    c.click('[data-nav=acc]');c.click('.tg [data-pg=wal]');c.wait_for_timeout(300);print(c.inner_text('#v')[:330].replace(chr(10),' '));c.click('[data-pg=wd]');c.fill('#wda','07701234567');c.click('#wdf .main');c.wait_for_timeout(400);print(TT(c));hub('crq');a.click('[data-wdok]');a.wait_for_timeout(500);print(TT(a),'cb',D('users/u07705550103','cb'),er)
    # misses
    c.click('[data-nav=home]');c.click('[data-qk=to]');c.fill('#pq','لاي ديوان الحاج');c.click('#qf button');c.wait_for_timeout(900);hub('hood');a.wait_for_timeout(300);print('miss',a.locator('[data-mad]').count());a.click('[data-mad]');a.wait_for_timeout(500);a.click('#pkok');a.wait_for_timeout(500);print(TT(a),a.locator('[data-mad]').count(),a.locator('[data-sptx]').count());c.wait_for_timeout(200);c.fill('#pq','ديوان الحاج');c.click('#qf button');c.wait_for_timeout(500);print('found',c.locator('[data-qp]').count())
    print([g.evaluate('document.documentElement.scrollWidth') for g in(a,c,d1)],er)
    x.unroute_all(behavior='ignoreErrors')
