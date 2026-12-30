from h import *
with P() as p:
    db=seed(plan=85,tcOn=True)
    for i in range(1,12):
        k=str(20000000+i);b=2 if i==11 else 1
        db['tc/'+k]={'ser':'M%02d-%03d'%(b,1 if b==2 else i),'k':'g','st':'on','u':'u'+ph['c'] if i==1 else '','dn':'نور' if i==1 else '','at':TS(now()+i)};db['tcm/'+k]={'bal':0,'lx':''};db['tcp/'+k]={'c':'5555','nm':'','ph':'','n':0,'g':'','by':'','at':TS(0)}
    h=H(p,db);a=h.page('a');a.wait_for_timeout(400);a.locator('[data-sec=tcd]').first.evaluate("e=>e.click()");a.wait_for_timeout(1200);R=lambda:a.locator('[data-tz^="opn|"]').count()
    ck('الكل',R()==11,R());a.locator('[data-tz="hid|20000011"]').click();a.wait_for_timeout(400);ck('إخفاء واحد',R()==10 and h.db(a,'tc/20000011')['hid']==True,toast(a))
    a.wait_for_timeout(5000);a.locator('[data-tz="fl|2"]').evaluate("e=>scrollTo(0,e.getBoundingClientRect().top+scrollY-200)");a.wait_for_timeout(200);a.screenshot(path='/tmp/h1.png');ck('عرض',wide(a)<=390,wide(a))
    a.click('[data-tz="hdb|M01"]');a.wait_for_timeout(500);ck('إخفاء دفعة',R()==0 and 'كل الكارتات مخفية' in a.inner_text('#v'));a.click('[data-tz="fl|1"]');a.wait_for_timeout(200);ck('المستعمل يبقى يطلع',R()==1,R())
    a.click('[data-tz="fl|2"]');a.wait_for_timeout(200);ck('المخفية',R()==11);a.wait_for_timeout(4500);a.screenshot(path='/tmp/h2.png');a.click('[data-tz="hid|20000003"]');a.wait_for_timeout(300);a.click('[data-tz="fl|"]');a.wait_for_timeout(200);ck('رجع',R()==1,R())
    a.fill('#tzmn','2');a.click('#tzm .main');a.wait_for_selector('[data-tz="hdp|"]',timeout=20000);n=R();a.click('[data-tz="hdp|"]');a.wait_for_timeout(500);ck('إخفاء بعد الطباعة',R()==n-2 and a.locator('[data-tz="hdp|"]').count()==0,(n,R()))
    a.fill('#tzfv','M01-005');a.click('#tzf button');a.wait_for_timeout(700);ck('البحث يلگى المخفي',a.locator('[data-tz="cls|"]').count()==1)
    ck('غير مثبت بدون شحن',a.locator('[data-tz="chg|"]').count()==0);a.click('[data-tz="cls|"]');a.wait_for_timeout(300);a.fill('#tzfv','M01-001');a.click('#tzf button');a.wait_for_selector('[data-tz="chg|"]');a.wait_for_timeout(5200);a.screenshot(path='/tmp/h3.png');a.click('[data-tz="chg|"]');a.wait_for_selector('#beb');a.wait_for_timeout(5200);a.screenshot(path='/tmp/h4.png');print(a.inner_text('#beb')[:300]);print(a.evaluate("document.getElementById('beb').outerHTML.slice(0,900)"));ck('يفتح رصيد صاحبه','نور' in a.inner_text('#beb'))
    end()
