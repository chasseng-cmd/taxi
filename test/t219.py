from h import *
import re
# أرقام الدعم (٢): كل طرق كتابة اليوزر والرقم، والأسباب الواضحة للرفض، والنسخة القديمة. ثلاث خانات وكل وحدة بمفتاحها وزر حفظ واحد. المطفي ما يوصل لأي جهاز غير المدير
S='/tmp/p218_';I=lambda k:'u'+ph[k];WN='07812345678';TL='07898765432'
def go(g,a):g.evaluate("a=>{document.querySelector('#zz')?.remove();const b=document.createElement('button');b.id='zz';Object.assign(b.dataset,a);document.querySelector('#v').append(b);b.click()}",a);g.wait_for_timeout(350)
SV=lambda a:(a.click('#snf .main'),a.wait_for_timeout(700))
st=lambda a,k:a.inner_text(f'[data-sns={k}]');on=lambda a,k:a.get_attribute(f'[data-snw={k}]','aria-checked')=='true'
def op(h):
    a=h.page('a');a.wait_for_timeout(500);a.click('.mg [data-sec=set]');a.wait_for_selector('#snf');a.wait_for_timeout(300);return a
def sup(c):
    go(c,{'a':'support'});r=c.eval_on_selector_all('#v a[href^="tel:"],#v a[href*="wa.me"]','l=>l.map(e=>e.getAttribute("href").split("?")[0])');go(c,{'a':'supback'});return r
with P() as p:
    db=seed(plan=85,tel=TL);db['audit/sup']={'v':2,'tel':TL,'num':WN,'usr':'mishwar_12','tOn':True,'nOn':False,'uOn':False};h=H(p,db);a=op(h)
    # كل طرق الكتابة
    a.click('[data-snw=uOn]')
    for n,t,r in(('بدون @','mishwar_test','mishwar_test'),('فراغ حوله',' @mishwar_a ','mishwar_a'),('علامات مخفية','\u2068\u200e@mishwar_b\u2069\u200f','mishwar_b'),('فراغ لاصق','@mishwar_c\u00a0','mishwar_c'),('أرقام عربية','@mishwar٣٤','mishwar34'),('حروف كبيرة','@Mishwar_D','mishwar_d'),('بيه رقم طويل','@taxi7801234567','taxi7801234567'),('رابط','https://wa.me/u/mishwar_e','mishwar_e'),('رابط ثاني','https://wa.me/mishwar.f?text=x','mishwar.f'),('@ بعدها فراغ','@ mishwar_g','mishwar_g')):
        a.click('[data-sn=usr]');a.keyboard.press('Control+A');a.keyboard.insert_text(t);SV(a);ck('ينحفظ: '+n,h.db(a,'config/main')['wa']==r and a.input_value('[data-sn=usr]')=='@'+r,(h.db(a,'config/main')['wa'],toast(a)))
    for n,t,m in(('عربي','مشوار','إنگليزية'),('فراغ بالنص','my name','فراغ'),('قصير','ab','٣'),('رقم',WN,'رقم الواتساب'),('موقع','taxi.com','ما يصير'),('شرطة','taxi-najaf','إنگليزية')):
        a.fill('[data-sn=usr]',t);SV(a);ck('ينرفض بسبب واضح: '+n,h.db(a,'config/main')['wa']=='mishwar_g' and m in toast(a),toast(a));ck(' وكلامه باقي',a.input_value('[data-sn=usr]')==t)
    a.screenshot(path=S+'7.png');a.fill('[data-sn=usr]','@mishwar_g');a.fill('[data-sn=num]','0781234');SV(a);ck('رقم ناقص','مو صحيح' in toast(a) and h.db(a,'audit/sup')['num']==WN,toast(a));a.fill('[data-sn=num]','٠٧٨١٢٣٤٥٦٧٩');SV(a);ck('رقم بالعربي',h.db(a,'audit/sup')['num']=='07812345679',toast(a))
    a.fill('[data-sn=usr]','');SV(a);ck('مسح اليوزر يطفيه',h.db(a,'config/main')['wa']=='' and not on(a,'uOn'),toast(a));ck('عرض',wide(a)<=390);h.b.close()
    # نسخة قديمة حفظت بالشكل القديم: مطفي، وبيه يوزر
    for n,w0,sp,r in(('مطفي وبيه رقم',{'wa':'','tel':'','supOff':True},{'wa':WN,'tel':TL},[TL,WN,'',0,0,0]),('مطفي وبيه يوزر',{'wa':'','tel':'','supOff':True},{'wa':'old_user','tel':''},['','','@old_user',0,0,0]),('شغال بيوزر',{'wa':'old_user','tel':TL},None,[TL,'','@old_user',1,0,1]),('نسخة قديمة غيرت الرقم بعدنا',{'wa':'07811110000','tel':''},{'v':2,'tel':TL,'num':WN,'usr':'x_1','tOn':True,'nOn':False,'uOn':True},[TL,'07811110000','@x_1',0,1,0])):
        db=seed(plan=85);db['config/main'].update(w0)
        if sp:db['audit/sup']=sp
        h=H(p,db);a=op(h);q=[a.input_value(f'[data-sn={k}]') for k in('tel','num','usr')]+[int(on(a,k)) for k in('tOn','nOn','uOn')];ck(n,q==r,q);h.b.close()
    end()
