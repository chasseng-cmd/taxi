from h import *
import re
# أرقام الدعم: ثلاث خانات وكل وحدة بمفتاحها وزر حفظ واحد. المطفي ما يوصل لأي جهاز غير المدير
S='/tmp/p218_';I=lambda k:'u'+ph[k];WN='07812345678';TL='07898765432'
def go(g,a):g.evaluate("a=>{document.querySelector('#zz')?.remove();const b=document.createElement('button');b.id='zz';Object.assign(b.dataset,a);document.querySelector('#v').append(b);b.click()}",a);g.wait_for_timeout(350)
SV=lambda a:(a.click('#snf .main'),a.wait_for_timeout(700))
st=lambda a,k:a.inner_text(f'[data-sns={k}]');on=lambda a,k:a.get_attribute(f'[data-snw={k}]','aria-checked')=='true'
def op(h):
    a=h.page('a');a.wait_for_timeout(500);a.click('.mg [data-sec=set]');a.wait_for_selector('#snf');a.wait_for_timeout(300);return a
def sup(c):
    go(c,{'a':'support'});r=c.eval_on_selector_all('#v a[href^="tel:"],#v a[href*="wa.me"]','l=>l.map(e=>e.getAttribute("href").split("?")[0])');go(c,{'a':'supback'});return r
with P() as p:
    db=seed(plan=85,wa=WN,tel=TL);h=H(p,db);a=op(h);c=h.page('c');d=h.page('d')
    ck('ثلاث خانات وزر واحد',a.locator('#snf [data-sn]').count()==3 and a.locator('#snf .main').count()==1);ck('أول فتح مثل ما جان',on(a,'tOn') and on(a,'nOn') and not on(a,'uOn') and st(a,'tel')=='يطلع للزبائن والسواق' and st(a,'usr')=='فارغ');ck('عند الزبونة الاثنين',sup(c)==['tel:'+TL,'https://wa.me/964'+WN[1:]],sup(c))
    a.evaluate("document.querySelector('#snf').scrollIntoView()");a.screenshot(path=S+'1.png')
    a.click('[data-snw=uOn]');a.wait_for_timeout(200);ck('اليوزر الفارغ ما يشتغل',not on(a,'uOn') and 'اكتب اليوزر' in toast(a))
    # كتابة بطيئة ويا تحديث
    a.click('[data-sn=usr]');a.keyboard.type('@mish',delay=60);h.put(a,'config/main',{'zz':1});a.wait_for_timeout(700);a.keyboard.type('war_١٢',delay=90);ck('الكتابة باقية',a.input_value('[data-sn=usr]') in('@mishwar_12','@mishwar_١٢'),a.input_value('[data-sn=usr]'));ck('ينبه إنه ما محفوظ','بعده ما محفوظ' in st(a,'usr'))
    a.click('[data-snw=uOn]');a.wait_for_timeout(500);ck('المفتاح مباشرة من الخانة ما يضيع الاسم',on(a,'uOn') and '@mishwar_1' in a.input_value('[data-sn=usr]') and h.db(a,'config/main')['wa']==WN);a.evaluate("document.querySelector('#snf').scrollIntoView()");a.screenshot(path=S+'2.png')
    a.evaluate("()=>{const b=document.querySelector('#snf .main');b.click();b.click()}");a.wait_for_timeout(900);y=h.db(a,'config/main');ck('انحفظ والناس عدهم اليوزر بس',y['wa']=='mishwar_12' and y['tel']==TL and WN not in json.dumps(y) and h.db(a,'config/pub')=={'wa':'mishwar_12'},(y['wa'],toast(a)));ck('الحالات',st(a,'num').startswith('ما يطلع هسه') and st(a,'usr')=='يطلع للزبائن والسواق',st(a,'num'));a.wait_for_timeout(2600);a.evaluate("document.querySelector('#snf').scrollIntoView()");a.screenshot(path=S+'3.png')
    for g,n in((c,'الزبونة'),(d,'السائق')):ck(n+' يفتح على اليوزر',sup(g)==['tel:'+TL,'https://wa.me/mishwar_12'],sup(g))
    go(c,{'a':'support'});c.screenshot(path=S+'4.png');go(c,{'a':'supback'})
    a.click('[data-snw=uOn]');SV(a);ck('طفى اليوزر: يرجع الرقم',sup(c)[-1:]==['https://wa.me/964'+WN[1:]] and h.db(a,'audit/sup')['usr']=='mishwar_12',sup(c))
    a.click('[data-snw=nOn]');SV(a);y=h.db(a,'config/main');ck('الاتصال بس، وما ينفتح واتساب على رقم الاتصال',sup(c)==['tel:'+TL] and h.db(a,'config/pub')=={'wa':''} and y['supOff'] is True,sup(c));a.click('[data-snw=tOn]');SV(a);ck('كلها مطفية: ولا زر',sup(c)==[] and sup(d)==[] and TL not in json.dumps(h.db(a,'config/main')),sup(c));a.wait_for_timeout(2600);a.evaluate("document.querySelector('#snf').scrollIntoView()");a.screenshot(path=S+'5.png');go(c,{'a':'support'});c.screenshot(path=S+'6.png');go(c,{'a':'supback'})
    a.reload();a.wait_for_timeout(1500);a.click('.mg [data-sec=set]');a.wait_for_selector('#snf');a.wait_for_timeout(400);ck('بعد الفتح من جديد: محفوظات ومطفيات',[a.input_value(f'[data-sn={k}]') for k in('tel','num','usr')]==[TL,WN,'@mishwar_12'] and not any(on(a,k) for k in('tOn','nOn','uOn')))
    ck('عرض',wide(a)<=390 and wide(c)<=390);h.b.close()
    end()
