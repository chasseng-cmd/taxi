from h import *
with P() as p:
    db=seed(plan=85,tcOn=True)
    for i in range(1,12):
        k=str(20000000+i);b=2 if i==11 else 1
        db['tc/'+k]={'ser':'M%02d-%03d'%(b,1 if b==2 else i),'k':'g','st':'on','u':'u'+ph['c'] if i==1 else '','dn':'نور' if i==1 else '','at':TS(now()+i)};db['tcm/'+k]={'bal':0,'lx':''};db['tcp/'+k]={'c':'5555','nm':'','ph':'','n':0,'g':'','by':'','at':TS(0)}
    h=H(p,db);a=h.page('a');a.wait_for_timeout(400);adz(a,{'sec':'cdb'});R=lambda:a.locator('[data-tz^="bo|"]').count();V=lambda:a.inner_text('#v')
    ck('الوجبتين',R()==2,R());ck('الكارتات مخفية بالبداية',a.locator('[data-tz^="opn|"]').count()==0);a.click('[data-tz="bo|M01"]');a.wait_for_timeout(300);ck('تنفتح كارتات الوجبة',a.locator('[data-tz^="opn|"]').count()==10);a.screenshot(path='/tmp/h1.png');ck('عرض',wide(a)<=390,wide(a))
    a.click('[data-tz="hdb|M02"]');a.wait_for_timeout(500);ck('إخفاء وجبة',R()==1 and h.db(a,'tc/20000011')['hid']==True);a.click('[data-tz="hdb|M01"]');a.wait_for_timeout(500);ck('كلها مخفية',R()==0 and 'كلها مخفية' in V(),V()[:300]);a.click('[data-tz="fl|2"]');a.wait_for_timeout(200);ck('المخفية',R()==2);a.screenshot(path='/tmp/h2.png');a.click('[data-tz="hdb|M01"]');a.wait_for_timeout(400);a.click('[data-tz="fl|"]');a.wait_for_timeout(200);ck('رجعت',R()==1 and 'M01' in V())
    adz(a,{'sec':'cdm'});a.click('[data-ckw=p]');a.wait_for_timeout(200);a.fill('#tzmn','2');a.click('#tzm .main');a.wait_for_selector('[data-tz="hdp|"]',timeout=20000);a.click('[data-tz="hdp|"]');a.wait_for_timeout(500);ck('إخفاء بعد الطباعة',sum(1 for k,v in h.db(a).items() if k.startswith('tc/') and v['ser'].startswith('M03') and v.get('hid'))==2 and a.locator('[data-tz="hdp|"]').count()==0)
    ck('الرقم يلگى المخفي',bkf(a,'M02-001')==1 and a.locator('[data-tz="cls|"]').count()==1);a.click('[data-tz="cls|"]');a.wait_for_timeout(300);bkf(a,'M01-001');a.wait_for_selector('#beb');a.screenshot(path='/tmp/h3.png');ck('يفتح رصيد صاحبه','نور' in a.inner_text('#beb'))
    end()
