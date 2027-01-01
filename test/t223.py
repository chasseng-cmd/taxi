from h import *
# الدفعة ٦: مفتاح لكل محافظة بالإدارة، وزر يفتح الكل
S='/tmp/p223_';I=lambda k:'u'+ph[k]
def go(g,a):g.evaluate("a=>{document.querySelector('#zz')?.remove();const b=document.createElement('button');b.id='zz';Object.assign(b.dataset,a);document.querySelector('#v').append(b);b.click()}",a);g.wait_for_timeout(600)
GV=lambda m:m.eval_on_selector_all('#v [data-gv] option','l=>l.map(x=>x.value)')
tx=lambda g:g.inner_text('#v')
with P() as p:
    db=seed(plan=85,hlp=True);h=H(p,db);h.nosel=True;h.ask=True;m=h.page('m');m.wait_for_timeout(1500);ck('البداية: النجف واللي إلها سعر بس',set(GV(m))=={'النجف','كربلاء','بغداد'},GV(m))
    a=h.page('a');a.wait_for_timeout(700);ck('سطر بالإدارة',a.locator('#v [data-sec=gov]').count()==1 and 'مفتوح ٣ من ١٩' in a.inner_text('#v [data-sec=gov]'),a.inner_text('#v [data-sec=gov]') if a.locator('#v [data-sec=gov]').count() else tx(a)[:300]);go(a,{'sec':'gov'});a.wait_for_timeout(500);ck('١٩ مفتاح',a.locator('[data-gvw]').count()==19 and 'مفتوح ٣ من ١٩' in tx(a),tx(a)[:200]);ck('النجف ما تنسد',a.locator('[data-gvw="النجف"]').is_disabled());a.screenshot(path=S+'1.png')
    b4={k:v for k,v in h.db(a,'config/main').items() if k not in('gvs','fp')}
    a.click('[data-gvw="بابل"]');a.wait_for_timeout(700);m.wait_for_timeout(400);ck('فتح بابل يوصل الزبون مباشرة','بابل' in GV(m) and 'البصرة' not in GV(m),GV(m));ck('باقي الإعدادات مثل ما هي',all(y.get(k)==v or k=='rate' and all(y[k][q]==w for q,w in v.items()) for y in[h.db(a,'config/main')] for k,v in b4.items()))
    a.evaluate("()=>{const b=document.querySelector('[data-gvx=\"1\"]');b.click();b.click()}");a.wait_for_timeout(900);m.wait_for_timeout(400);ck('زر يفتح الكل',len(GV(m))==19 and 'مفتوح ١٩ من ١٩' in tx(a),(len(GV(m)),tx(a)[:120]));a.screenshot(path=S+'2.png')
    # الزبون مختار وجهة بكربلاء، والمدير يسدها
    m.select_option('#v [data-gv]','كربلاء');m.wait_for_timeout(300);NOM['sub']='حي الحسين';m.click('[data-qk=to]');m.wait_for_timeout(500);m.locator('#qr .gar button',has_text='كربلاء').first.click();m.wait_for_timeout(1500);NOM['sub']='حي الأمير';ck('كربلاء بسعرها','٣٥٬٠٠٠' in tx(m),tx(m)[:600]);a.click('[data-gvw="كربلاء"]');a.wait_for_timeout(800);m.wait_for_timeout(500);ck('انسدت: ما ينطلب إلها','بعدها ما مفتوحة بـكربلاء' in tx(m) and m.locator('.ordm').count()==0 and 'كربلاء' not in GV(m) if m.locator('#v [data-gv]').count() else 'بعدها ما مفتوحة بـكربلاء' in tx(m),tx(m)[:900]);m.screenshot(path=S+'3.png',full_page=True)
    a.click('[data-gvx="0"]');a.wait_for_timeout(800);ck('النجف بس','مفتوح ١ من ١٩' in tx(a),tx(a)[:120]);ck('عرض',wide(a)<=390 and wide(m)<=390);h.b.close()
    # زبون بكربلاء وهي مسدودة
    db=seed(plan=85);db['config/main']['gvs']={'كربلاء':False};h=H(p,db);h.nosel=True;h.ask=True;h.x.set_geolocation({'latitude':32.6164,'longitude':44.0324});m=h.page('m');m.wait_for_timeout(2500);ck('بمحافظة مسدودة: يفتح على النجف وينگله','كربلاء' not in GV(m) and m.eval_on_selector('#v [data-gv]','e=>e.value')=='النجف',GV(m));m.click('[data-qk=to]');m.wait_for_timeout(500);m.locator('#qr .gar button',has_text='حي السعد').first.click();m.wait_for_timeout(1500);ck('ما ينطلب منها','ما مفتوحة' in tx(m) and m.locator('.ordm').count()==0,tx(m)[:700]);h.b.close()
    end()
