from h import *
import re
# اسم الواتساب بالحساب، وظهور رقم الرجال: إجباري أو اختياري. النساء اختياري دائماً
S='/tmp/p204_';I=lambda k:'u'+ph[k]
N9=str.maketrans('٠١٢٣٤٥٦٧٨٩','0123456789')
def has(g,k):return ph[k][1:] in re.sub(r'[\s\u200e\u200f\u2066-\u2069-]','',g.evaluate("document.querySelector('#v').outerHTML").translate(N9))
def go(g,a):g.evaluate("a=>{document.querySelector('#zz')?.remove();const b=document.createElement('button');b.id='zz';Object.assign(b.dataset,a);document.querySelector('#v').append(b);b.click()}",a);g.wait_for_timeout(350)
def num(g):go(g,{'nav':'acc'});g.locator('#v [data-pg=num]').first.evaluate('e=>e.click()');g.wait_for_timeout(350);return g.inner_text('#v')
def wu(g,v):num(g);g.wait_for_selector('#wui:not([disabled])');g.fill('#wui',v);g.click('#wuf .main');g.wait_for_timeout(500);return toast(g)
def order(g,want=None):
    go(g,{'nav':'home'})
    if want is not None and g.locator(f'[data-want="{want}"]').count():g.locator(f'[data-want="{want}"]').first.click();g.wait_for_timeout(300)
    g.select_option('[data-s=to]','حي السعد');g.wait_for_timeout(500);g.click('[data-a=order]');g.wait_for_timeout(1800);l=[(k,t) for k,t in h.trips(g).items() if t['cust']==g.evaluate('sessionStorage.u') and t['status']=='search'];return l[-1] if l else (None,toast(g))
def till(g,f,ms=8000):
    while ms>0 and not f():g.wait_for_timeout(400);ms-=400
    return f()
def on(g,k='d'):
    go(g,{'nav':'home'});L=lambda:any(h.db(g,c+'/'+I(k)) for c in('live','lf','la'))
    for _ in range(4):
        if till(g,L,3000):return
        g.evaluate("document.querySelector('[data-a=on]')?.click()")
def wal(g):return g.locator('#v [data-wul]')
def fin(g,k):h.put(g,k,{'status':'closed'});g.wait_for_timeout(1200)
def mk(fem=False,**x):
    db=seed(plan=85,crOn=True,**x)
    if fem:db['users/'+I('d')].update(name='أم زهراء',g='f');db['drivers/'+I('d')].update(name='أم زهراء',fem=True,fw=False)
    db['drivers/'+I('d2')]['ok']=0;return db
with P() as p:
    h=H(p,mk());d=h.page('d');d.wait_for_timeout(800);d.click('[data-a=on]');w(d,'متاح');m=h.page('m');c=h.page('c');c.wait_for_timeout(1500)
    # الوضع الافتراضي مثل اليوم
    t=num(m);ck('الزبون: إجباري افتراضياً','يطلع للسائق اللي يقبل طلبك' in t and m.locator('[data-hp]').count()==0,t);t=num(d);ck('السائق: إجباري افتراضياً','يطلع للزبون' in t and d.locator('[data-hp]').count()==0,t);t=num(c);ck('الزبونة: اختياري',c.locator('[data-hp]').count()==3 and 'غير مرئي' in t)
    k,t=order(m);ck('رقم الزبون بالطلب',t and t.get('custPhone')==ph['m'],t);d.wait_for_selector('[data-a=accept]');d.click('[data-a=accept]');d.wait_for_timeout(1500);T=h.db(d,k);ck('رقم السائق يوصل',T['drv']['phone']==ph['d'] and 'wu' not in T['drv'],T['drv']);ck('الزبون يشوف رقم السائق',has(m,'d') and wal(m).count()==0);ck('السائق يشوف رقم الزبون',has(d,'m') and wal(d).count()==0)
    # الاسم أثناء الرحلة
    ck('رقم بدل الاسم ما ينقبل','مو الرقم' in wu(m,'07800000000') and not h.db(m,'users/'+I('m')).get('wu'));ck('عربي ما ينقبل','مو الرقم' in wu(m,'مهند'))
    ck('ينحفظ',wu(m,'@Muhanad_٧')=='انحفظ الاسم.' and h.db(m,'users/'+I('m'))['wu']=='muhanad_7' and m.input_value('#wui')=='@muhanad_7',(toast(m),h.db(m,'users/'+I('m')).get('wu')));m.wait_for_timeout(500);ck('وصل للرحلة',h.db(m,k).get('custWu')=='muhanad_7',h.db(m,k).get('custWu'));go(d,{'nav':'home'});ck('السائق يشوف زر الاسم',wal(d).count()==1 and wal(d).get_attribute('href').startswith('https://wa.me/muhanad_7?text=%') and '@muhanad_7' in wal(d).inner_text());d.evaluate("document.querySelector('#v [data-wul]').scrollIntoView({block:'center'})");d.wait_for_timeout(200);d.screenshot(path=S+'drv.png')
    ck('المسح',wu(m,'')=='انمسح الاسم.');m.wait_for_timeout(700);ck('يختفي بوقته',h.db(m,k).get('custWu')=='' and wal(d).count()==0,h.db(m,k).get('custWu'));wu(m,'muhanad_7');m.wait_for_timeout(600);h.put(m,k,{'status':'ride'});ck('ينمسح من تبدي الرحلة',till(m,lambda:h.db(m,k).get('custWu')=='' and wal(d).count()==0),h.db(m,k).get('custWu'));fin(m,k)
    # الإدارة: اختياري
    a=h.page('a');a.wait_for_timeout(600);a.click('.mg [data-sec=set]');a.wait_for_timeout(400);ck('زرين بالإدارة',a.locator('[data-numv]').count()==4 and a.get_attribute('[data-numv="numD|m"]','aria-pressed')=='true' and a.get_attribute('[data-numv="numC|m"]','aria-pressed')=='true')
    for x in('numD|o','numC|o'):a.click(f'[data-numv="{x}"]');a.wait_for_timeout(600)
    y=h.db(a,'config/main');ck('انحفظ اختياري',y['numD']=='o' and y['numC']=='o',toast(a));a.evaluate("document.querySelector('[data-numv]').scrollIntoView({block:'center'})");a.wait_for_timeout(2500);a.screenshot(path=S+'adm.png')
    t=num(m);ck('الزبون يختار',m.locator('[data-hp]').count()==2 and m.get_attribute('[data-hp=a]','aria-pressed')=='true');m.click('[data-hp=n]');m.wait_for_timeout(500);ck('الزبون مخفي',h.db(m,'users/'+I('m'))['hp']=='n' and 'غير مرئي' in m.inner_text('#v'));m.wait_for_timeout(2500);m.evaluate('scrollTo(0,0)');m.screenshot(path=S+'cust.png')
    num(d);d.click('[data-hp=n]');d.wait_for_timeout(500);ck('السائق مخفي',h.db(d,'drivers/'+I('d'))['hp']=='n');ck('السائق يكتب اسمه',wu(d,'ali.taxi')=='انحفظ الاسم.');on(d)
    k,t=order(m);ck('طلب بدون رقم',t and 'custPhone' not in t,t);d.wait_for_selector('[data-a=accept]');d.click('[data-a=accept]');d.wait_for_timeout(1800);T=h.db(d,k);ck('السائق بدون رقم وبالاسم',T['status']=='acc' and T['drv']['phone']=='' and T['drv']['wu']=='ali.taxi',(T['status'],T['drv'],toast(d)))
    ck('الزبون: الاسم بدل الرقم',not has(m,'d') and wal(m).count()==1 and 'رقم السائق غير مرئي' in m.inner_text('#v'),m.inner_text('#v')[:500]);m.evaluate("document.querySelector('#v [data-wul]').scrollIntoView({block:'center'})");m.wait_for_timeout(200);m.screenshot(path=S+'trip.png');ck('السائق: الاسم بدل الرقم',till(m,lambda:wal(d).count()==1) and not has(d,'m'),h.db(d,k).get('custWu'));go(m,{'a':'sos'});ck('الطوارئ: مذكر','رقم السائق محفوظ' in m.evaluate("decodeURIComponent([...document.querySelectorAll('#v a')].map(a=>a.href).join(' '))") or m.locator('#v a[href*=wa]').count()==0)
    go(m,{'a':'back'});h.put(m,k,{'status':'done'});m.wait_for_timeout(1500);ck('يختفي بعد الرحلة',wal(m).count()==0 and wal(d).count()==0);fin(m,k)
    # رجعت إجباري: الرقم يطلع حتى إذا مختار مخفي
    for x in('numD|m','numC|m'):a.click(f'[data-numv="{x}"]');a.wait_for_timeout(600)
    t=num(m);ck('إجباري: ماكو اختيار',m.locator('[data-hp]').count()==0 and 'يطلع للسائق' in t);on(d);k,t=order(m);ck('إجباري: رقم الزبون',t and t.get('custPhone')==ph['m'],t);d.wait_for_selector('[data-a=accept]');d.click('[data-a=accept]');d.wait_for_timeout(1500);ck('إجباري: رقم السائق',h.db(d,k)['drv']['phone']==ph['d']);fin(m,k)
    ck('عرض',all(wide(x)<=390 for x in(a,m,d)));h.b.close()
    # الزبونة والسائقة: ما يتأثرن بزر الإدارة، والاسم بس إذا كتبنه
    for v in('m','o'):
        h=H(p,mk(True,numD=v,numC=v));d=h.page('d');d.wait_for_timeout(800);d.click('[data-a=on]');w(d,'متاح');c=h.page('c');c.wait_for_timeout(1500);k,t=order(c);ck(v+' زبونة: بدون رقم',t and 'custPhone' not in t,t);d.wait_for_selector('[data-a=accept]');d.click('[data-a=accept]');d.wait_for_timeout(1500);T=h.db(d,k);ck(v+' ولا رقم ولا اسم',not T.get('custPhone') and not T.get('custWu') and not has(d,'c') and wal(d).count()==0);num(d);ck(v+' السائقة تختار',d.locator('[data-hp]').count()==3)
        ck(v+' الاسم مخفي أول شي','غير مرئي' in wu(c,'noor.najaf') and c.get_attribute('[data-wh=n]','aria-pressed')=='true',toast(c));c.wait_for_timeout(1500);go(d,{'nav':'home'});ck(v+' مكتوب وما يطلع',not h.db(c,k).get('custWu') and wal(d).count()==0,h.db(c,k).get('custWu'));num(c)
        c.click('[data-hp=a]');till(c,lambda:h.db(c,k).get('custPhone')==ph['c']);c.wait_for_timeout(800);ck(v+' الرقم وحده',h.db(c,k).get('custPhone')==ph['c'] and not h.db(c,k).get('custWu') and has(d,'c') and wal(d).count()==0);c.click('[data-hp=n]');till(c,lambda:not h.db(c,k).get('custPhone'))
        c.click('[data-wh=f]');ck(v+' للسائقات: السائقة تشوفه',till(c,lambda:h.db(c,k).get('custWu')=='noor.najaf') and not h.db(c,k).get('custPhone'));c.click('[data-wh=n]');ck(v+' ترجع تخفيه',till(c,lambda:h.db(c,k).get('custWu')==''));c.click('[data-wh=a]');till(c,lambda:h.db(c,k).get('custWu')=='noor.najaf');c.wait_for_timeout(500);go(d,{'nav':'home'});ck(v+' السائقة تشوف الاسم بس',wal(d).count()==1 and not has(d,'c') and not h.db(c,k).get('custPhone'));num(c);c.wait_for_timeout(2500);c.evaluate('scrollTo(0,0)');c.set_viewport_size({'width':390,'height':1150});c.wait_for_timeout(300);c.screenshot(path=S+'fem.png');ck(v+' عرض',wide(c)<=390);fin(c,k)
        wu(d,'um.zahraa');ck(v+' السائقة: مخفي أول',d.get_attribute('[data-wh=n]','aria-pressed')=='true');go(d,{'nav':'home'});m=h.page('m')
        for who,g,x,ex in(('زبون','m','f',None),('زبونة','c','f','um.zahraa'),('زبون','m','a','um.zahraa')):
            G=m if g=='m' else c;num(d);d.click(f'[data-wh={x}]');d.wait_for_timeout(500);on(d);k,t=order(G)
            if not k:ck(v+' طلب '+who,False,t);continue
            d.wait_for_selector('[data-a=accept]');d.click('[data-a=accept]');till(d,lambda:h.db(d,k)['status']=='acc');ck(f'{v} {who} واختيارها {x}',h.db(d,k)['drv'].get('wu')==ex,h.db(d,k)['drv'].get('wu'));fin(G,k)
        h.b.close()
    # المساعد: نفس الخانة بحسابه، وماكو مكان جديد يطلع رقمه
    db=mk();db['helpers/'+I('m')]={'name':'مهند','p':{'sup':True,'ver':True}};db['users/'+I('c')]['ver']=ph['c'];h=H(p,db);m=h.page('m');m.wait_for_timeout(600);print('مساعد',m.evaluate("[...document.querySelectorAll('[data-nav],[data-mode]')].map(e=>e.dataset.nav||'mode:'+e.dataset.mode)"));m.locator('[data-mode=c]').first.evaluate('e=>e.click()') if m.locator('[data-mode=c]').count() else None;m.wait_for_timeout(600);ck('المساعد يكتب اسمه',wu(m,'helper_1')=='انحفظ الاسم.' and h.db(m,'users/'+I('m'))['wu']=='helper_1',toast(m));c=h.page('c');go(c,{'a':'support'});ck('ولا أثر عند الزبونة',not has(c,'m') and 'helper_1' not in c.inner_text('#v'));h.b.close()
    # الحجز: رقم أو اسم
    db=mk();db['drivers/'+I('d')]['dirOn']=True;h=H(p,db);c=h.page('c');c.wait_for_timeout(1200);go(c,{'svc':'b'});c.wait_for_timeout(500)
    if c.locator('[data-px=wph]').count():
        c.select_option('[data-s=to]','المناذرة');c.wait_for_timeout(400);dt=c.evaluate("(()=>{const d=new Date(Date.now()+6*36e5);d.setMinutes(0);return new Date(d-d.getTimezoneOffset()*6e4).toISOString().slice(0,16)})()");e=c.locator('[data-px=at]');e.fill(dt);e.dispatch_event('change');e=c.locator('[data-px=wph]');e.fill('@noor.najaf');e.dispatch_event('change');c.wait_for_timeout(300);c.locator('[data-a=book]').first.evaluate('e=>e.click()') if c.locator('[data-a=book]').count() else print(c.evaluate("[...document.querySelectorAll('#v button')].map(b=>JSON.stringify(b.dataset)+b.innerText)"));c.wait_for_timeout(1500)
        B=[(a.split('/')[1],b) for a,b in h.db(c).items() if a.startswith('bkp/')];ck('الحجز باسم الواتساب',B and B[0][1]=={'p':'noor.najaf'},(B,toast(c)))
        if B:d=h.page('d');d.wait_for_timeout(600);h.put(d,'bk/'+B[0][0],{'st':'ok','by':I('d'),'dv':{'name':'أبو علي','car':'k','plate':'1','fem':False}});go(d,{'svc':'b'});go(d,{'pg':'past'});go(d,{'nav':'home'});d.wait_for_timeout(1500);ck('السائق يشوف زر الاسم بالحجز',d.locator('[data-wul]').count()==1 and 'tel:noor' not in d.evaluate("document.querySelector('#v').innerHTML"),d.inner_text('#v')[:300])
    else:ck('خانة الحجز',False,c.inner_text('#v')[:300])
    h.b.close();end()
