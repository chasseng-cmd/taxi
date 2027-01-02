from h import *
# «اراسل كزبون الاداره ما تطلع مراسلتي»: حساب الإدارة بوضع الزبون/السائق، والزبون والسائق والمساعد، ورد الإدارة
S='/tmp/p225_';I=lambda k:'u'+ph[k]
def say(g,t):g.wait_for_selector('#stext');g.fill('#stext',t);g.press('#stext','Enter');g.wait_for_timeout(900)
def sup(g):g.evaluate("()=>{document.querySelector('#zz')?.remove();const b=document.createElement('button');b.id='zz';b.dataset.a='support';document.querySelector('#v').append(b);b.click()}");g.wait_for_timeout(600)
tx=lambda g:g.inner_text('#v')
mode=lambda g,k:(g.evaluate("k=>{const b=document.createElement('button');b.dataset.mode=k;document.querySelector('#v').append(b);b.click()}",k),g.wait_for_timeout(1800))
back=lambda g:(g.evaluate("document.querySelector('#adb [data-mode=a]').click()"),g.wait_for_timeout(2000))
last=lambda g,k:h.db(g,'support/'+I(k))['msgs'][-1]
with P() as p:
    db=seed(plan=85,hlp=True);old=now()-40*864e5
    db['support/'+I('c')]={'name':'نور حسين','phone':ph['c'],'role':'c','msgs':[{'w':'u','t':'رسالة قديمة','k':old}],'at':TS(old),'open':False,'seen':True}
    db['support/'+I('a')]={'name':'المدير','phone':ph['a'],'role':'c','msgs':[{'w':'u','t':'محادثة قبلها','k':now()-9e6}],'at':TS(now()-9e6),'open':False,'seen':True}
    h=H(p,db);a=h.page('a');a.wait_for_timeout(900)
    for k,t in(('c','هذا المدير كزبون'),('d','هذا المدير كسائق')):
        mode(a,k);sup(a);ck(k+': شاشة الدعم مثل الزبون','مراسلة' not in a.inner_text('#v h2') and 'محادثة مباشرة' in tx(a),tx(a)[:200]);ck(k+': محادثته القديمة تطلع','محادثة قبلها' in tx(a),tx(a)[:300]);say(a,t)
        v=h.db(a,'support/'+I('a'));ck(k+': تنحفظ رسالة منه وتنتظر الرد',v['msgs'][-1]['w']=='u' and v['msgs'][-1]['t']==t and v['open'] is True,v);ck(k+': القديم ما ينمسح',v['msgs'][0]['t']=='محادثة قبلها',[m['t'] for m in v['msgs']]);ck(k+': تطلع عنده بجهته',a.locator('.msg.me').last.inner_text()==t);a.screenshot(path=S+k+'.png')
        back(a);a.evaluate("document.querySelector('[data-nav=hub]').click()");a.wait_for_timeout(700);ck(k+': تطلع باللوحة','الدردشات' in tx(a) and a.evaluate("[...document.querySelectorAll('#v .tile')].some(e=>e.innerText.includes('الدردشات')&&/[1-9١-٩]/.test(e.innerText))"),tx(a)[:700]);a.screenshot(path=S+k+'adm.png')
        a.evaluate("i=>{const b=document.createElement('button');b.dataset.sup=i;document.querySelector('#v').append(b);b.click()}",I('a'));a.wait_for_timeout(500);ck(k+': تنفتح باللوحة',t in tx(a) and 'مراسلة' in tx(a),tx(a)[:200]);say(a,'رد على '+k);v=h.db(a,'support/'+I('a'));ck(k+': رد الإدارة',v['msgs'][-1]['w']=='s' and v['open'] is False and v['seen'] is False,v);a.evaluate("document.querySelector('[data-a=supback]').click()");a.wait_for_timeout(400)
    mode(a,'c');sup(a);ck('الرد يوصل لوضع الزبون','رد على d' in tx(a) and a.locator('.msg').last.evaluate("e=>!e.classList.contains('me')"),tx(a)[:400]);back(a)
    n=len(h.db(a,'support/'+I('a'))['msgs']);ck('كل المحادثة باقية',n==5,n)
    for k,t in(('c','زبونة عادية'),('d','سائق عادي')):
        g=h.page(k);g.wait_for_timeout(900);sup(g);say(g,t);v=h.db(g,'support/'+I(k));ck(k+' عادي: توصل',v['msgs'][-1]['t']==t and v['msgs'][-1]['w']=='u' and v['open'],v);a.wait_for_timeout(700)
        a.evaluate("document.querySelector('[data-nav=hub]').click()");a.wait_for_timeout(500);a.evaluate("i=>{const b=document.createElement('button');b.dataset.sup=i;document.querySelector('#v').append(b);b.click()}",I(k));a.wait_for_timeout(500);ck(k+' عادي: باللوحة',t in tx(a),tx(a)[:200]);say(a,'هلا '+k);g.wait_for_timeout(700);ck(k+' عادي: الرد يوصله','هلا '+k in tx(g),tx(g)[:300])
    ck('القديمة أكثر من شهر ما تنمسح',h.db(a,'support/'+I('c'))['msgs'][0]['t']=='رسالة قديمة')
    # الإدارة تراسل شخص محادثته أقدم من شهر: ما تنمسح
    h.b.close()
    db=seed(plan=85,hlp=True);db['support/'+I('c')]={'name':'نور حسين','phone':ph['c'],'role':'c','msgs':[{'w':'u','t':'رسالة قديمة','k':old}],'at':TS(old),'open':False,'seen':True};h=H(p,db);a=h.page('a');a.wait_for_timeout(1200)
    a.evaluate("document.querySelector('[data-nav=drv]')?.click()");a.evaluate("document.querySelector('[data-nav=hub]').click()");a.wait_for_timeout(300);a.evaluate("()=>{const b=document.createElement('button');b.dataset.a='users';document.querySelector('#v').append(b);b.click()}");a.wait_for_timeout(1200)
    a.evaluate("i=>{const b=document.createElement('button');b.dataset.sup=i;document.querySelector('#v').append(b);b.click()}",I('c'));a.wait_for_timeout(900);say(a,'مراسلة جديدة');v=h.db(a,'support/'+I('c'));ck('الإدارة تكتب لمحادثة أقدم من شهر: القديم يبقى',[m['t'] for m in v['msgs']]==['رسالة قديمة','مراسلة جديدة'],v)
    h.b.close()
    # المساعد بوضع الزبون
    db=seed(plan=85);db['helpers/'+I('m')]={'name':'مهند','p':{'sup':True,'ver':True}};h=H(p,db);a=h.page('a');g=h.page('m');g.wait_for_timeout(1200);mode(g,'c');sup(g);say(g,'المساعد كزبون');v=h.db(g,'support/'+I('m'));ck('المساعد بوضع الزبون: توصل',v['msgs'][-1]['w']=='u' and v['open'],v)
    a.evaluate("document.querySelector('[data-nav=hub]').click()");a.wait_for_timeout(700);ck('المدير يشوفها',a.evaluate("[...document.querySelectorAll('#v .tile')].some(e=>e.innerText.includes('الدردشات')&&/[1-9١-٩]/.test(e.innerText))"),tx(a)[:600]);h.b.close()
    # نفس الموبايل: يطلع من حساب الإدارة ويدخل بحساب زبون
    db=seed(plan=85);h=H(p,db);a=h.page('a');a.wait_for_timeout(900);mode(a,'c');sup(a);a.evaluate("()=>{const b=document.createElement('button');b.dataset.a='out';document.querySelector('#v').append(b);b.click()}");a.wait_for_timeout(3500);ck('طلع من الحساب',a.locator('#v input[type=password]').count()>0,tx(a)[:200])
    a.evaluate("m=>localStorage.pw=JSON.stringify({[m]:'123456'})",ph['c']+'@phone.banat-taxi.app');a.fill('#v input[type=tel]',ph['c']);a.fill('#v input[type=password]','123456');a.locator('#v form button.main').first.click();a.wait_for_timeout(2500);ck('دخل الزبون','نور' in a.inner_text('body') and a.locator('#adb').is_hidden(),a.inner_text('body')[:300]);sup(a);ck('شاشة الزبون نظيفة','محادثة مباشرة' in tx(a) and a.locator('.msg').count()==0,tx(a)[:300]);say(a,'زبون بنفس الموبايل');v=h.db(a,'support/'+I('c'));ck('رسالته تنتظر الرد',v and v['msgs'][-1]['w']=='u' and v['open'] and v['phone']==ph['c'],v);ck('محادثة المدير ما تغيرت',h.db(a,'support/'+I('a')) is None,h.db(a,'support/'+I('a')));h.b.close()
end()
