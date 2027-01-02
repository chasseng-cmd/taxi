from h import *
import re,time
# الدفعة ٣: المحافظة أول، البحث، سهم الوجهة، وجهة الحلة، سهم الرجوع للتطبيق، ومفتاح Waze
S='/tmp/p211_';I=lambda k:'u'+ph[k]
def go(g,a):g.evaluate("a=>{document.querySelector('#zz')?.remove();const b=document.createElement('button');b.id='zz';Object.assign(b.dataset,a);document.querySelector('#v').append(b);b.click()}",a);g.wait_for_timeout(450)
def tx(g):return g.inner_text('#v')
def fixpk(g,la=None,lo=None):
    g.wait_for_selector('#pk:not([hidden])');g.wait_for_timeout(700)
    g.evaluate("document.querySelector('#pkok').disabled=false;document.querySelector('#pkok').click()");g.wait_for_timeout(1300)
with P() as p:
    db=seed(plan=85,crOn=True);db['config/main']['gvs']={g['n']:True for g in json.load(open(APP+'geo.json',encoding='utf8'))};db['drivers/'+I('d2')]['ok']=0;h=H(p,db);h.nosel=True;h.ask=True
    m=h.page('m');m.wait_for_timeout(1500)
    v=tx(m);ck('المحافظة أول والبحث يمها',m.locator('#v .gvr .gvs').count()==1 and 'النجف' in m.inner_text('#v .gvr') and 'اختيار الحي' not in v,v[:400]);R=m.evaluate("(()=>{const a=document.querySelector('#v .gvs').getBoundingClientRect(),b=document.querySelector('#v .gvr .srb').getBoundingClientRect(),s=document.querySelector('#v .tosec').getBoundingClientRect(),x=document.querySelector('#v .gvr .srb span');return a.bottom<=b.top&&a.width>=s.width-28&&a.height>=48&&b.width>=s.width-28&&b.height>=60&&x.getBoundingClientRect().height<34&&x.scrollWidth<=x.clientWidth})()");ck('المحافظة فوگ، والبحث بعرض المربع وسطر واحد',R);m.screenshot(path=S+'home.png')
    o=m.eval_on_selector_all('#v [data-gv] option','l=>l.map(x=>x.textContent)');ck('المحافظات كلها والنجف أول',o[0]=='النجف' and len(o)==19 and {'كربلاء','بغداد','بابل','حلبجة','البصرة'}<=set(o),o)
    # بحث داخل النجف
    m.click('[data-qk=to]');m.wait_for_selector('#pq');m.wait_for_timeout(1200);m.locator('#pq').press_sequentially('السعد',delay=90);m.wait_for_timeout(900);ck('البحث يطلع ويا الكتابة','حي السعد' in m.inner_text('#qr'),m.inner_text('#qr')[:200]);m.screenshot(path=S+'search.png');m.locator('#qr .crow',has_text='حي السعد').first.click();m.wait_for_timeout(1300)
    v=tx(m);ck('الحي ينفهم وحده والسعر يطلع','٣٬٠٠٠' in v and 'ثبّت الوجهة بالخارطة' in v and 'بيا حي' not in v,v[:600]);ck('النقطة الدالة اختيارية وتحت الوجهة','أقرب نقطة دالة (اختياري)' in m.get_attribute('#note','placeholder'));m.fill('#note','يم جامع');ck('خانتها تشتغل',m.input_value('#note')=='يم جامع');m.screenshot(path=S+'to.png',full_page=True)
    # تثبيت السهم
    NOM['sub']='حي السعد';m.click('[data-a=fxto]');m.wait_for_selector('#pk:not([hidden])');m.wait_for_timeout(900);m.screenshot(path=S+'pin.png');ck('زر ثبّت',m.inner_text('#pkok').strip()=='ثبّت');fixpk(m);ck('تثبتت','الوجهة مثبتة' in tx(m),tx(m)[:400]);ck('النقطة الدالة ما انمسحت',m.input_value('#note')=='يم جامع')
    # الطلب بدون تثبيت يمشي
    m.click('[data-a=qclr]');m.wait_for_timeout(500);m.click('[data-qk=to]');m.wait_for_timeout(600);ck('آخر الأماكن تطلع','آخر الأماكن' in m.inner_text('#qr') and 'حي السعد' in m.inner_text('#qr'),m.inner_text('#qr')[:200]);m.screenshot(path=S+'recent.png');m.click('#qr [data-qr="0"]');m.wait_for_timeout(1000)
    # وجهة الحلة: نفس اسم الحي بس بعيد
    m.click('[data-a=qclr]');m.wait_for_timeout(300);NOM['sub']='حي السلام';m.evaluate("()=>{}");m.click('[data-qk=to]');m.wait_for_timeout(500)
    m.evaluate("document.querySelector('[data-a=qmap]').click()");m.wait_for_selector('#pk:not([hidden])');m.wait_for_timeout(500);NOM['x']=1
    m.evaluate("()=>{const L=window.L;const P=L.Map.prototype;if(!P._gc){P._gc=P.getCenter;P.getCenter=function(){return this.getContainer().id==='pkm'&&window.HIL?L.latLng(32.48,44.43):P._gc.call(this)}}window.HIL=1}");fixpk(m);m.evaluate("window.HIL=0");v=tx(m);ck('الحلة ما تنحسب بسعر النجف','برا المناطق' in v and m.locator('.ordm').count()==0,v[:700]);m.screenshot(path=S+'hilla.png',full_page=True)
    # كربلاء
    m.click('[data-a=qclr]');m.wait_for_timeout(300);NOM['sub']='حي الحسين';NOM['l']=[{'name':'مستشفى الحسين','display_name':'مستشفى الحسين، كربلاء','lat':'32.60','lon':'44.03'}];m.select_option('#v [data-gv]','كربلاء');m.wait_for_timeout(300);m.click('[data-qk=to]');m.wait_for_timeout(500);ck('أقضية المحافظة جاهزة',all(x in m.inner_text('#qr') for x in('كربلاء','الهندية','عين التمر')),m.inner_text('#qr')[:300]);m.locator('#pq').press_sequentially('مستشفى',delay=80);m.wait_for_timeout(700);m.click('#qr [data-qs]');m.wait_for_timeout(1200);ck('يبحث داخل كربلاء',any('bounded=1' in u and 'viewbox=43' in u for u in SEEN) and 'مستشفى الحسين' in m.inner_text('#qr'),(SEEN[-1:],m.inner_text('#qr')[:200]));m.screenshot(path=S+'karbala.png');m.locator('#qr .crow').first.click();m.wait_for_timeout(1500);v=tx(m);ck('سعر كربلاء','ما ينحسب' not in v and m.locator('.ordm').count()==1,v[:600]);NOM['l']=None
    m.click('[data-a=qclr]');m.wait_for_timeout(400);ck('ترجع النجف','النجف' in m.inner_text('#v .gvr'));NOM['sub']='حي السعد'
    # لمس الخارطة ما يغير وجهة مختارة
    m.click('[data-qk=to]');m.wait_for_timeout(500);m.click('#qr [data-qr="0"]');m.wait_for_timeout(900);a0=m.inner_text('#v .srh');m.mouse.click(200,250);m.wait_for_timeout(900);ck('لمس الخارطة ما يغير الوجهة',m.inner_text('#v .srh')==a0,(a0,m.inner_text('#v .srh')))
    # الرحلة: سهم الرجوع والشريط
    h.ask=False;d=h.page('d');d.wait_for_timeout(600);d.click('[data-a=on]');w(d,'متاح');m.wait_for_timeout(800)
    if not m.locator('.ordm').count():m.wait_for_timeout(800)
    m.click('[data-a=order]');d.wait_for_selector('[data-a=accept]');d.click('[data-a=accept]');d.wait_for_timeout(900);m.wait_for_timeout(600)
    b=m.locator('#bka');ck('سهم رجوع للتطبيق مكتوب',b.is_visible() and 'رجوع للتطبيق' in b.inner_text());x=b.bounding_box();ck('باليمين',x['x']>195,x);m.evaluate('scrollTo(0,0)');m.wait_for_timeout(300);m.screenshot(path=S+'trip.png');b.click();m.wait_for_timeout(700);ck('يتصفح والشريط موجود',m.locator('#trs').is_visible() and m.locator('#nav').is_visible() and 'رحلتك جارية' in m.inner_text('#trs'),m.inner_text('body')[:200]);m.screenshot(path=S+'strip.png')
    for n in('past','win','acc'):
        if m.locator(f'#nav [data-nav={n}]').count():m.click(f'#nav [data-nav={n}]');m.wait_for_timeout(500);ck('الشريط بـ'+n,m.locator('#trs').is_visible())
    st=next(iter(t['status'] for t in h.trips(m).values() if t['status']!='closed'));ck('الرحلة باقية',st=='acc',st);m.click('#trs');m.wait_for_timeout(600);ck('يرجع للخارطة',m.locator('#trs').count()==0 and m.locator('#bka').is_visible() and 'أبو علي' in tx(m));ck('ماكو شريط أسفل بالخارطة',not m.locator('#nav').is_visible())
    m.click('#bka');m.wait_for_timeout(400);m.click('#nav [data-nav=home]');m.wait_for_timeout(500);ck('الرئيسية ترجع للرحلة','أبو علي' in tx(m) and m.locator('#trs').count()==0)
    # Waze
    ck('Waze مخفي عند السائق','Waze' not in tx(d) and d.locator('a.gmap,[data-wz]').count()==0,tx(d)[:400]);d.screenshot(path=S+'drv.png');a=h.page('a');go(a,{'sec':'price'});a.evaluate("document.querySelector('[data-a=wzsw]').click()");a.wait_for_timeout(600);ck('المفتاح يشغلها',h.db(a,'config/main').get('wz')==True and a.get_attribute('[data-a=wzsw]','aria-checked')=='true');d.wait_for_timeout(500);ck('تطلع عند السائق','Waze' in tx(d));a.locator('[data-a=wzsw]').scroll_into_view_if_needed();a.screenshot(path=S+'wz.png');a.click('[data-a=wzsw]');a.wait_for_timeout(500);ck('وتنطفي','Waze' not in tx(d))
    end()
