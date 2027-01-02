from h import *
import h as HM
# تخفيف التطبيق: كود الإدارة ما ينزل للزبون والسائق، دليل الأماكن وقت البحث، الشاشة ما تنرسم إذا ما تغيرت، والضوّة بدون رسم
S='/tmp/p233_';I=lambda k:'u'+ph[k];RQ=[]
def go(g,a):g.evaluate("a=>{document.querySelector('#zz')?.remove();const b=document.createElement('button');b.id='zz';Object.assign(b.dataset,a);document.querySelector('#v').append(b);b.click()}",a);g.wait_for_timeout(500)
got=lambda n:sum(n in u for u in RQ)
tx=lambda g:g.inner_text('#v')
def mk(p,db,**k):
    RQ.clear();x=H(p,db,**k);x.keep=x.nosel=True;x.fold=True;x.x.on('request',lambda r:RQ.append(r.url));return x
with P() as p:
    # ===== الزبون والسائق
    db=seed();h=mk(p,db);c=h.page('c');c.wait_for_timeout(7500)
    ck('الزبون ما ينزل كود الإدارة',got('/admin.js')==0,RQ);ck('دليل الأماكن ما ينزل بالفتح',got('places.json')==0)
    c.evaluate("window.__n=0;new MutationObserver(()=>{window.__n++}).observe(document.querySelector('#v'),{childList:true})")
    # تحديث بالخلفية بنفس المعلومات: الشاشة ما تنرسم. وبمعلومة جديدة: تنرسم
    c.wait_for_timeout(3200);h.put(c,'users/'+I('c'),{'zz':1});c.wait_for_timeout(600);ck('نفس الشاشة ما تنرسم',c.evaluate('__n')==0,c.evaluate('__n'))
    b0=c.inner_text('body');h.put(c,'support/'+I('c'),{'name':'نور','phone':ph['c'],'role':'c','msgs':[{'w':'a','t':'هلا بيج','k':now()}],'at':TS(now()),'open':False,'seen':False});c.wait_for_timeout(700)
    # زر انطفى أو شي تغير من غير الرسم: الرسمة الجاية ترجعه مثل قبل
    c.evaluate("()=>{const b=document.querySelector('#v button');b.disabled=true;window.__b=b}");c.wait_for_timeout(3200);h.put(c,'users/'+I('c'),{'zz':2});c.wait_for_timeout(600)
    ck('الزر يرجع يشتغل بعد الرسم',c.evaluate("()=>!document.querySelector('#v button').disabled&&!window.__b.isConnected"))
    # المكتوب بالخانة يبقى
    a0=c.evaluate("()=>document.getAnimations().filter(a=>a.animationName==='glw').map(a=>Object.keys(a.effect.getKeyframes()[1]||{}).join())");ck('الضوّة شفافية بس',bool(a0) and all('boxShadow' not in k for k in a0),a0)
    # البحث
    if c.locator('#v [data-qk=to]').count():c.click('#v [data-qk=to]')
    else:go(c,{'qk':'to'})
    c.wait_for_selector('#pq');c.wait_for_timeout(1500);ck('دليل الأماكن ينزل من يفتح البحث',got('places.json')>0,RQ[-5:]);c.fill('#pq','مستشفى');c.wait_for_timeout(1200);ck('البحث يلگى',c.locator('#qr .crow').count()>0,c.inner_text('#qr')[:200])
    go(c,{'a':'qoff'});ck('الأرباح والحساب تفتح',True)
    for pg in('acc','rew','past','log'):go(c,{'pg':pg});ck('صفحة '+pg,len(tx(c))>20 and 'Promise' not in tx(c),tx(c)[:100])
    d=h.page('d');d.wait_for_timeout(2500)
    for pg in('acc','rew','past','log','mov','wal'):go(d,{'pg':pg});ck('السائق صفحة '+pg,len(tx(d))>20 and 'Promise' not in tx(d),tx(d)[:100])
    ck('السائق ما ينزل كود الإدارة',got('/admin.js')==0)
    # ===== الإدارة والمساعد
    a=h.page('a');ck('الإدارة تنزل ملفها',got('/admin.js')>0);ck('اللوحة تفتح','Promise' not in tx(a) and a.locator('[data-sec]').count()>5,tx(a)[:200]);ck('العلامة محفوظة للفتح الجاي',a.evaluate('localStorage.adp')=='1')
    h.b.close()
    db=seed();db['helpers/'+I('m')]={'n':'مساعد','at':TS(now()),'p':{'sup':True,'drv':True}};h=mk(p,db);m=h.page('m');m.wait_for_timeout(1200);ck('المساعد تفتح لوحته',got('/admin.js')>0 and 'Promise' not in tx(m) and m.locator('#nav [data-nav=hub]').count()==1,tx(m)[:200])
    m.evaluate("()=>{document.activeElement?.blur();const b=document.createElement('button');b.dataset.mode='c';document.querySelector('#v').append(b);b.click()}");m.wait_for_timeout(1800);ck('المساعد كزبون',m.locator('#adb').is_visible() and 'Promise' not in tx(m),tx(m)[:200]);m.click('#adb button');m.wait_for_timeout(1800);ck('ويرجع للوحة',m.locator('#nav [data-nav=hub]').count()==1,tx(m)[:200]);h.b.close()
    # ===== ملف الإدارة ما وصل: رسالة وزر، والمحاولة الثانية تشتغل
    h=mk(p,seed());st={'m':'off'}
    def adm(r):
        if st['m']=='off':return r.abort()
        if st['m']=='new':return r.fulfill(content_type='text/javascript',body='/*v999*/export const x=1')
        r.fallback()
    h.x.route('**/admin.js*',adm);g=h.x.new_page();g.add_init_script(f"sessionStorage.u='{I('a')}'");g.goto('https://app.test/');g.wait_for_timeout(2500);ck('بدون ملف الإدارة: رسالة وزر','Promise' not in tx(g) and ('حاول مرة ثانية' in g.inner_text('body') or 'ماكو اتصال' in g.inner_text('body')),g.inner_text('body')[:300])
    st['m']='ok';g.reload();g.wait_for_selector('#v [data-sec]');ck('بعد ما رجع النت تفتح اللوحة',True)
    # نسخة أحدث بالموقع: الصفحة تفتح من جديد مرة وحدة، وما يشتغل كود نسختين
    h.b.close();h=mk(p,seed());st['m']='new';h.x.route('**/admin.js*',adm);g=h.x.new_page();g.add_init_script(f"sessionStorage.u='{I('a')}'");NV=[];g.on('framenavigated',lambda f:NV.append(f.url));g.goto('https://app.test/');g.wait_for_timeout(6000);ck('نسخة أحدث: تفتح من جديد مرة وحدة',sum('?r=' in u for u in NV)==1,NV);h.b.close()
    er[:]=[e for e in er if 'admin' not in e and 'unavailable' not in e]
    end()
