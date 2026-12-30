from h import *
import hashlib,re
N=lambda k:'u'+ph[k]
src=open('t92.py').read().split("    T=lambda")[1].split("\n")[0]
exec('T=lambda'+src)
DAY=864e5
L=lambda k,n,f,kk,d=0,w='':{'uid':N(k),'name':'x','k':kk,'f':f,'n':n,'at':TS(int(now()-d*DAY)),'by':N('a'),**({'w':w} if w else {})}
with P() as p:
    db=seed(plan=85,cards=True,tcOn=False,ad=True,rate={'wdD':50000})
    PIN=[re.search(r"db\['upin/'\+N\('m'\)\]=(\{.*?\})",open('t91.py').read())]
    db['upin/'+N('c')]={'c':'2580','n':0,'g':'','by':'','at':TS(now()),'tr':''}
    db['users/'+N('c')].update(cb=20000);db['users/'+N('m')].update(cb=20000)
    db['ledger/L1']=L('c',20000,'cb','top',5);db['ledger/L2']=L('m',15000,'cb','top',1)
    code='12345678901234';db['cards/'+hashlib.sha256(('banat-card|'+code).encode()).hexdigest()]={'ser':'001-001','v':5000,'b':'B1','st':'new'}
    db['trips/T1']=T(1,status='closed',paid='ok',pay='w',wl=4000);db['trips/T1']['com']=15
    h=H(p,db);h.ask=True
    # الزبون: الواجهة
    c=h.page('c');c.wait_for_timeout(700);r=c.evaluate("[...document.querySelectorAll('.duo .dt')].map(e=>{const b=e.getBoundingClientRect();return[Math.round(b.left),Math.round(b.width),Math.round(b.height),e.innerText.replace(/\\n/g,' ')]})")
    ck('مربعين، الأجرة يمين والرصيد يسار',len(r)==2 and r[0][0]>r[1][0] and r[0][1:3]==r[1][1:3] and 'دفع الأجرة' in r[0][3] and '٢٠٬٠٠٠' in r[1][3],r)
    c.locator('.duo').scroll_into_view_if_needed();c.click('[data-a=pyo]');c.wait_for_timeout(300);n=c.locator('#payb .sq').count();ck('طرق الدفع',n>=4,n);c.locator('#payb').scroll_into_view_if_needed();c.screenshot(path='/tmp/w1.png');c.click('[data-pay=w]');c.wait_for_timeout(200);ck('اختار من رصيدي','من رصيدي' in c.inner_text('.dt.fee'));c.click('[data-pay=c]')
    # حسابي
    c.click('[data-nav=acc]');c.wait_for_timeout(400);ck('ثلاث خانات',c.locator('.mny .sq').count()==3);c.screenshot(path='/tmp/w2.png')
    c.click('.mny [data-pg=wal]');c.wait_for_timeout(900);v=c.inner_text('#v');ck('رقم المحفظة ٨',bool(re.search(r'رقم محفظتك\s*\d{4}\s?\d{4}',v)),v[:200]);ck('محفظة للشحن بس','سحب' not in v and 'تحويل رصيد' not in v,v);c.screenshot(path='/tmp/w3.png',full_page=True)
    c.click('[data-a=back]');c.wait_for_timeout(300);c.click('[data-nav=acc]');c.click('.mny [data-pg=snd]');c.wait_for_timeout(400);ck('تحويل','منو يحوّل لمنو' in c.inner_text('#v'));c.screenshot(path='/tmp/w4.png',full_page=True)
    c.click('[data-nav=acc]');c.click('.mny [data-pg=wd]');c.wait_for_timeout(900);v=c.inner_text('#v');ck('توصلك ١٨ ألف','١٨٬٠٠٠' in v and '٢٬٠٠٠' in v,v[:500]);c.fill('#wda','07701234567');c.screenshot(path='/tmp/w5.png',full_page=True)
    c.fill('#wdn','10000');c.wait_for_timeout(100);ck('يتغير وية الكتابة','٩٬٠٠٠' in c.inner_text('#wdx'),c.inner_text('#wdx'));c.click('#wdf .main');c.wait_for_timeout(700);ck('وصل الطلب','وصل الإدارة' in c.inner_text('#v'),toast(c))
    # الإدارة
    a=h.page('a');a.click('[data-nav=hub]') if a.locator('[data-nav=hub]').count() else 0;a.wait_for_timeout(300);a.locator('[data-sec=crq]').first.click();a.wait_for_timeout(500);a.click(f'[data-wdok="{N("c")}"]');a.wait_for_timeout(1500);d=h.db(a);ck('انحجز',d['users/'+N('c')]['cb']==10000,(d['users/'+N('c')]['cb'],toast(a)));lg=[z for k,z in d.items() if k.startswith('ledger/') and z['k']=='wd'];ck('السجل',len(lg)==1 and lg[0]['n']==-10000 and lg[0]['w'].startswith('عمولة 1000'),lg);a.screenshot(path='/tmp/w6.png',full_page=True)
    ck('ادفعله ٩ آلاف','٩٬٠٠٠' in a.inner_text('#v'));c.wait_for_timeout(500);ck('الزبون يشوف الحجز',c.locator('.wst .ok').count()==2);a.click(f'[data-wdpd="{N("c")}"]');a.wait_for_timeout(900);c.wait_for_timeout(300);c.screenshot(path='/tmp/w7.png',full_page=True);c.click('[data-wdgot="0"]');c.wait_for_timeout(700);a.wait_for_timeout(300);ck('ما وصلني','ما وصله' in a.inner_text('#v'));a.click(f'[data-wdpd="{N("c")}"]');a.wait_for_timeout(700);c.click('[data-wdgot="1"]');c.wait_for_timeout(700);a.wait_for_timeout(300);ck('خلص',a.locator('[data-wdpd]').count()==0 and c.locator('.wst').count()==0,c.inner_text('#v')[:300]);ck('يسحب بأي وقت','بأي وقت' in c.inner_text('#v') or c.locator('#wdf').count()==0 and 'المرة الجاية' in c.inner_text('#v'),c.inner_text('#v')[:300])
    # شحن جديد ما ينسحب
    m=h.page('m');m.click('[data-nav=acc]');m.click('.mny [data-pg=wd]');m.wait_for_timeout(900);v=m.inner_text('#v');ck('بدون مدة','٢٠٬٠٠٠' in v and '١٨٬٠٠٠' in v and m.input_value('#wdn')=='20000' and 'أيام' not in v,v[:300])
    # يتحايل برسالة ويطلب أكثر
    s=h.db(m).get('support/'+N('m'));h.put(m,'support/'+N('m'),{'name':'مهند','phone':ph['m'],'role':'c','msgs':[{'w':'u','t':'💸 سحب 30000 دينار. الحساب: نقداً','k':now()}],'at':TS(now()),'open':True,'seen':True});a.wait_for_timeout(700);a.click(f'[data-wdok="{N("m")}"]');a.wait_for_timeout(1200);ck('الإدارة توقفه',h.db(a,'users/'+N('m'))['cb']==20000 and 'ينسحب' in toast(a),toast(a))
    a.click(f'[data-wdno="{N("m")}"]');a.wait_for_timeout(700);m.wait_for_timeout(300);ck('رفض',m.locator('#wdf').count()==1)
    # السايق: أجور بدون عمولة، وإرجاع
    d=h.page('d');r=d.evaluate("[...document.querySelectorAll('.duo .dt')].map(e=>[Math.round(e.getBoundingClientRect().left),e.innerText.replace(/\\n/g,' ')])");ck('السايق مربعين',len(r)==2 and r[0][0]>r[1][0] and 'استلام الأجرة' in r[0][1],r);d.locator('.duo').scroll_into_view_if_needed();d.screenshot(path='/tmp/w8.png')
    d.click('[data-nav=acc]');d.click('.mny [data-pg=wd]');d.wait_for_timeout(1200);v=d.inner_text('#v');ck('السايق نفس العمولة','١٠٪' in v and 'بدون عمولة' not in v,v[:300]);d.fill('#wdn','4000');d.fill('#wda','07701234567');d.wait_for_timeout(100);ck('يوصله ٣٦٠٠','٣٬٦٠٠' in d.inner_text('#wdx') and '٤٠٠' in d.inner_text('#wdx'),d.inner_text('#wdx'));d.click('#wdf .main');d.wait_for_timeout(600);a.wait_for_timeout(300);a.click(f'[data-wdok="{N("d")}"]');a.wait_for_timeout(1300);ck('انحجز كامل',h.db(a,'drivers/'+N('d'))['cr']==16000,(h.db(a,'drivers/'+N('d'))['cr'],toast(a)));a.click(f'[data-wdbk="{N("d")}"]');a.wait_for_timeout(1200);ck('رجع',h.db(a,'drivers/'+N('d'))['cr']==20000,toast(a));d.wait_for_timeout(500);ck('يكدر يطلب مرة ثانية',d.locator('#wdf').count()==1 and 'تكدر تسحب' in d.inner_text('.wdn') and '١٥٬٠٠٠' in d.inner_text('.wdn'),d.inner_text('#v')[:200])
    d.click('[data-nav=acc]');d.click('.mny [data-pg=wal]');d.wait_for_timeout(500);v=d.inner_text('#v');ck('سلفة ضمن الشحن','سلفة' in v and 'من الإدارة' in v and 'من الوكيل' in v,v);d.screenshot(path='/tmp/w9.png',full_page=True)
    # باقي بطاقة الحك نقد
    c.click('[data-nav=home]');h.put(c,'users/'+N('c'),{'cb':0,'last':'T9'});t=T(1,status='done',paid='cash');t.update(cust=N('c'),custName='نور',custG='f',fare=3000,com=15);h.put(d,'trips/T9',t);c.reload();c.wait_for_timeout(1800);ck('مربعات الدفع بعد الرحلة',c.locator('.pvg .sq').count()==4,c.inner_text('#v')[:200]);c.click('[data-pv=h]');c.wait_for_timeout(300);c.screenshot(path='/tmp/w10.png',full_page=True)
    c.fill('#cdn',code);c.click('#cdf .gold');c.wait_for_selector('#brpp',timeout=9000);c.wait_for_timeout(400);ck('سؤال الباقي','٢٬٠٠٠' in c.inner_text('.chg'),c.inner_text('#v')[:300]);c.click('[data-tz="br:chg|1"]');c.wait_for_timeout(200);c.screenshot(path='/tmp/w11.png',full_page=True);b0=h.db(d,'drivers/'+N('d'))['cr'];c.fill('#brpp','2580');c.click('#brp .main');c.wait_for_timeout(1800);d.wait_for_timeout(1500);b1=h.db(d,'drivers/'+N('d'))['cr'];u=h.db(c,'users/'+N('c'));ck('السايق وصلته ٥ آلاف',b1-b0==5000 and u.get('cb',0)+u.get('cd',0)==0,(b0,b1,u,toast(c)));ck('خبر السايق','والباقي' in toast(d),toast(d))
    ck('العرض',wide(c)<=390 and wide(d)<=390 and wide(a)<=390);end()
