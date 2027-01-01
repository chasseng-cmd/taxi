import h as Q
from h import *
import math
# رقم ١: النجف والباقي بالكيلومتر (١٥٠٠ + ٣٥٠، لأقرب ٢٥٠)، والمناذرة والكوفة والحيرة بأسعارها الثابتة
S='/tmp/p229_';I=lambda k:'u'+ph[k];F=lambda km:max(250,round((1500+350*km)/250+1e-9)*250)
AF=lambda n:f'{n:,}'.replace(',','٬').translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩'))
def hv(a,b):
    r=math.pi/180;h=math.sin((b[1]-a[1])*r/2)**2+math.cos(a[1]*r)*math.cos(b[1]*r)*math.sin((b[0]-a[0])*r/2)**2;return 12742*math.asin(math.sqrt(h))
Q.ROUTE=lambda a,b:hv(a,b)*1300
tx=lambda g:g.inner_text('#v')
def add(g,**d):g.evaluate("d=>{document.querySelector('#zz')?.remove();const b=document.createElement('button');b.id='zz';Object.assign(b.dataset,d);document.querySelector('#v').append(b);b.click()}",d);g.wait_for_timeout(600)
def to(m,gv,name,sub=None):
    add(m,qk='to');m.wait_for_timeout(300)
    if gv:m.select_option('#sr [data-gv]',gv);m.wait_for_timeout(300)
    if sub:NOM['sub']=sub
    m.locator('#qr .gar button',has_text=name).first.click();m.wait_for_timeout(1700)
def km(m):
    import re;t=re.search('(?:الطريق|تقديرية) ([٠-٩٫]+) كم',tx(m));return float(t.group(1).replace('٫','.').translate(str.maketrans('٠١٢٣٤٥٦٧٨٩','0123456789'))) if t else None
def okf(m,n,lo,hi):
    k=km(m);ck(n,k is not None and any(AF(F(k+d)) in tx(m) for d in(-.049,0,.049)) and lo<=F(k)<=hi and '—' not in m.inner_text('#v') if m.locator('#v .kind').count() else k is not None and any(AF(F(k+d)) in tx(m) for d in(-.049,0,.049)) and lo<=F(k)<=hi,(k,k and F(k),tx(m)[:900]));return F(k or 0)
def okx(m,n,v):t=m.inner_text('#v');ck(n,AF(v) in t and 'سعر ثابت' in tx(m),(t,tx(m)[:500]))
ON=lambda d:d.evaluate("()=>{const b=document.querySelector('[data-a=on],[data-a=online],[data-a=go]');b&&b.click()}")
with P() as p:
    db=seed(plan=85);c0=db['config/main'];c0.pop('kmT');GE=json.load(open(APP+'geo.json',encoding='utf8'));c0['gvs']={g['n']:True for g in GE}
    h=H(p,db);h.nosel=True;h.ask=True;NOM['sub']='حي الأمير'
    # قبل ما تنفتح الإدارة بالنسخة الجديدة: الأسعار القديمة تمشي
    m=h.page('m');m.wait_for_timeout(1200);to(m,'','حي السعد');okx(m,'قبل فتح الإدارة: القديم',3000)
    a=h.page('a');a.wait_for_timeout(1800);y=h.db(a,'config/main');fp=y['fp'];ck('الإدارة تكتب الجدول الجديد',fp['u']=={'o':1500,'p':350,'r':250} and fp['w'].get('n|n')==1 and 'n|k1' not in fp['w'] and fp['g'].get('الحلة')=='~' and fp['g']['كربلاء']=='كربلاء',{k:v for k,v in fp.items() if k!='g'});ck('الأسعار القديمة محفوظة',y['rate']['near']==3000)
    m.wait_for_timeout(900);ck('الزبون ينتقل للكيلومتر بدون إعادة فتح','سعر ثابت' not in tx(m) and 'كم' in tx(m),tx(m)[:700]);okf(m,'حي السعد',1500,5500)
    to(m,'','حي الجامعة');near=okf(m,'قريبة: حي الجامعة',1500,2500);m.screenshot(path=S+'near.png',full_page=True);to(m,'','حي النداء');far=okf(m,'بعيدة: حي النداء',3000,5500);m.screenshot(path=S+'far.png',full_page=True)
    to(m,'','حي القدس');okf(m,'حي القدس من نقطته المعروفة',2500,5000)
    to(m,'','المناذرة');okx(m,'النجف والمناذرة ٦٬٠٠٠',6000);m.screenshot(path=S+'man.png',full_page=True);to(m,'','الكوفة');okx(m,'النجف والكوفة ٤٬٠٠٠',4000);m.screenshot(path=S+'kuf.png',full_page=True);to(m,'','الحيرة');okx(m,'النجف والحيرة ١٠٬٠٠٠',10000);m.screenshot(path=S+'hir.png',full_page=True)
    to(m,'كربلاء','كربلاء','كربلاء');kb=okf(m,'النجف وكربلاء بالكيلومتر',28000,42000);m.screenshot(path=S+'kar.png',full_page=True);to(m,'بابل','الحلة','حي ما معروف');hl=okf(m,'النجف والحلة',15000,40000);ck('المكان ما يسأل عن الحي','يا منطقة' not in tx(m),tx(m)[:600]);print('الأجور',near,far,kb,hl)
    # حي ما معروف مكانه: محل بنفس الاسم ما ينحسب حي، والزبون يثبت مكانه
    NOM['hit']={'category':'shop'};to(m,'النجف','حي الزهراء');ck('محل باسم الحي ما ينحسب عليه السعر','حدد نقطة' in tx(m) and m.locator('.ordm:not([disabled])').count()==0,tx(m)[:600]);NOM['hit']={'category':'place','lat':'32.012','lon':'44.345'};to(m,'','حي الزهراء');okf(m,'الحي من الخارطة',1500,4000);NOM.pop('hit')
    # طلب حقيقي بسعر الكيلومتر: الزبون والسائق
    d=h.page('d');d.wait_for_timeout(900);NOM['sub']='حي الأمير';to(m,'','حي السعد');k=F(km(m));ON(d);d.wait_for_timeout(1500)
    b=m.locator('.ordm');ck('زر الطلب موجود',b.count()==1,tx(m)[:500]);b.first.click();m.wait_for_timeout(1800);T=[v for v in h.trips(m).values()];ck('الرحلة انحفظت بالأجرة نفسها',len(T)==1 and abs(T[0]['fare']-k)<=250 and 'كم' in T[0]['label'],(T and (T[0]['fare'],T[0]['label']),k,toast(m),tx(m)[:200]))
    if T:ck('السائق يشوف الأجرة والمسافة',AF(T[0]['fare']) in tx(d),tx(d)[:500]);d.screenshot(path=S+'drv.png')
    h.b.close()
    # زبون داخل كربلاء
    h=H(p,db);h.nosel=True;h.ask=True;a=h.page('a');a.wait_for_timeout(1600);h.x.set_geolocation({'latitude':32.60,'longitude':44.01});NOM['sub']='كربلاء';m=h.page('m');m.wait_for_timeout(2500);ck('ينفتح على كربلاء',m.eval_on_selector('#v [data-gv]','e=>e.value')=='كربلاء',tx(m)[:300]);to(m,'','كربلاء');f=okf(m,'داخل كربلاء مو ٣٥ ألف',1500,5000);m.screenshot(path=S+'in.png',full_page=True);to(m,'','الهندية','ناحية');okf(m,'كربلاء والهندية',6000,18000)
    d=h.page('d');d.wait_for_timeout(900);ON(d);d.wait_for_timeout(1500);b=m.locator('.ordm');ck('الطلب من كربلاء مفتوح',b.count()==1 and b.is_enabled());b.first.click();m.wait_for_timeout(1800);T=[v for v in h.trips(m).values()];ck('رحلة كربلاء والهندية تنحفظ',len(T)==1 and T[0]['to']['n']=='الهندية',(T and T[0]['to'],toast(m)));h.b.close()
    # داخل محافظة بدون سعر: الحلة
    h=H(p,db);h.nosel=True;h.ask=True;a=h.page('a');a.wait_for_timeout(1600);h.x.set_geolocation({'latitude':32.478,'longitude':44.43});NOM['sub']='حي الجزائر';m=h.page('m');m.wait_for_timeout(2800);to(m,'','المحاويل','مدينة');okf(m,'الحلة والمحاويل بدون سعر محدد',5000,16000);ck('ما يگول بعدها ما محددة','بعدها' not in tx(m),tx(m)[:400]);m.screenshot(path=S+'hilla.png',full_page=True);h.b.close()
    # طريق الخرائط مقطوع: تقدير
    Q.ROUTE='off';NOM['sub']='حي الأمير';h=H(p,db);h.nosel=True;h.ask=True;a=h.page('a');a.wait_for_timeout(1600);m=h.page('m');m.wait_for_timeout(1500);to(m,'','حي السعد');ck('النت مقطوع عن الطريق: تقديرية','مسافة تقديرية' in tx(m),tx(m)[:600]);okf(m,'وسعرها يطلع',1500,5500);Q.ROUTE=lambda a,b:hv(a,b)*1300
    # الإدارة: الخانات والمفاتيح
    add(a,sec='price');a.wait_for_timeout(600);ck('خانات الكيلومتر',a.input_value('#kmo')=='1500' and a.input_value('#kmp')=='350' and a.input_value('#kmr')=='250' and '٤٬٠٠٠' in a.inner_text('#kmf'),a.inner_text('#kmf'));st=lambda:{b.get_attribute('data-kmt'):b.get_attribute('aria-checked')=='true' for b in a.locator('[data-kmt]').all()};ck('الثابتة ثلاث بس',[k for k,v in st().items() if v]==['الكوفة','المناذرة','الحيرة'],st());a.evaluate("document.querySelector('#kmf').scrollIntoView()");a.screenshot(path=S+'adm.png');a.evaluate("document.querySelector('#kmt').scrollIntoView()");a.wait_for_timeout(300);a.screenshot(path=S+'adm1.png')
    a.fill('#kmo','٢٠٠٠');a.fill('#kmp','4');a.click('#kmf .main');a.wait_for_timeout(500);ck('سعر غلط ينرفض','من ٥٠' in toast(a) and h.db(a,'config/main')['rate'].get('kmP') in(None,350),toast(a));a.click('#kmp');a.fill('#kmp','')
    for x in'٤٠٠':a.keyboard.type(x);a.wait_for_timeout(300);h.put(a,'config/main',{'zz':x})
    a.wait_for_timeout(5300);ck('الكتابة على مهل تبقى',a.input_value('#kmp') in('400','٤٠٠') and a.input_value('#kmo') in('2000','٢٠٠٠'),(a.input_value('#kmo'),a.input_value('#kmp')));a.click('#kmf .main');a.wait_for_timeout(900);y=h.db(a,'config/main');ck('انحفظ ووصل الجدول',y['rate']['kmO']==2000 and y['rate']['kmP']==400 and y['fp']['u']=={'o':2000,'p':400,'r':250},(y['rate'],y['fp'].get('u')));m.wait_for_timeout(700);kk=km(m);ck('الزبون يشوف السعر الجديد مباشرة',AF(round((2000+400*kk)/250)*250) in tx(m),(kk,tx(m)[:600]))
    a.click('[data-kmt="النجف"]');a.wait_for_timeout(900);m.wait_for_timeout(600);okx(m,'النجف ثابت: يرجع ٣٬٠٠٠',3000);a.click('[data-kmt="النجف"]');a.wait_for_timeout(900);m.wait_for_timeout(500);ck('ويرجع بالكيلومتر','كم' in tx(m))
    a.click('[data-kmt="الكوفة"]');a.wait_for_timeout(900);to(m,'','الكوفة');ck('الكوفة بالكيلومتر من مفتاحها','مسافة' in tx(m),tx(m)[:500]);a.click('[data-a=kmsw]');a.wait_for_timeout(900);m.wait_for_timeout(600);ck('رجّع كل أسعاري',all(st().values()));okx(m,'والزبون يشوفها',4000)
    a.click('[data-kmt="النجف"]');a.wait_for_timeout(700);a.click('[data-kmt="كربلاء"]');a.wait_for_timeout(700);add(a,sec='hood');a.select_option('#rta','حي الأمير');a.select_option('#rtb','حي السعد');a.fill('#rtp','2500');a.click('#rtf .main');a.wait_for_timeout(1000);to(m,'','حي السعد');okx(m,'سعر خاص جديد يمشي قبل الكيلومتر',2500)
    add(a,sec='gov');ck('المحافظات: بالكيلومتر','الأجرة بالكيلومتر' in tx(a) and 'بدون سعر' not in tx(a),tx(a)[:300]);ck('عرض',wide(a)<=390 and wide(m)<=390);h.b.close()
end()
