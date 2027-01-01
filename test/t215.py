from h import *
import re
import hashlib,base64
# إدارة الكارتات: أيقونة وحدة «إصدار الكارتات»، إصدار وبحث وطباعة ووجبات وجدول PDF
S='/tmp/p215_';I=lambda k:'u'+ph[k];sh=lambda c:hashlib.sha256(('banat-card|'+c).encode()).hexdigest();tx=lambda g:g.inner_text('#v')
def shot(g,n):g.evaluate("document.querySelector('#toast').hidden=true;scrollTo(0,0)");g.wait_for_timeout(200);g.screenshot(path=S+n+'.png',full_page=True)
with P() as p:
    db=seed(plan=85,cards=True,tcOn=True);C='12345678901234'
    db['batches/B1']={'no':1,'v':5000,'n':3,'shop':'أسواق النور','at':TS(now()-9e7),'kd':'c'}
    db['cards/'+sh(C)]={'ser':'001-001','v':5000,'b':'B1','st':'used','kd':'c','by':I('c'),'name':'نور حسين','to':'c','ut':TS(now()-6e6)}
    for i in(2,3):db['cards/'+sh('9999999999999'+str(i))]={'ser':'001-00%d'%i,'v':5000,'b':'B1','st':'new' if i==2 else 'off','kd':'c'}
    for i,(k,u,b) in enumerate((('22223333','c',0),('44445555','',6000),('66667777','',0))):
        db['tc/'+k]={'ser':'M01-00%d'%(i+1),'k':'g','st':'on','u':I(u) if u else '','np':False,'d':False,'dn':'نور' if u else '','at':TS(now())};db['tcm/'+k]={'bal':b,'lx':''};db['tcp/'+k]={'c':'5791','nm':'','ph':'','n':0,'g':'','by':'','at':TS(0)}
    h=H(p,db);h.ask=True;a=h.page('a');a.wait_for_timeout(900);a.evaluate("window.confirm=t=>{window.__c=t;return true}")
    t=a.locator('.tile');ck('مربع واحد بدل اثنين',a.locator('.tile[data-sec=cards]').count()==1 and a.locator('.tile[data-sec=tcd]').count()==0 and 'إصدار الكارتات' in a.inner_text('.tile[data-sec=cards]'));a.locator('.tile[data-sec=cards]').scroll_into_view_if_needed();a.screenshot(path=S+'0.png')
    hub=lambda:(a.evaluate("document.querySelector('[data-nav=hub]').click()"),a.wait_for_timeout(300),a.click('.tile[data-sec=cards]'),a.wait_for_timeout(700))
    hub();N0=a.locator('#v [data-sec]:not([data-sec=""])').evaluate_all("l=>l.map(e=>[e.dataset.sec,(e.querySelector('b')||e.querySelector('span span')||e).childNodes[0].textContent.trim()])");print(N0);shot(a,'1')
    bad=[]
    for k,n in N0:
        hub();a.click(f'#v [data-sec={k}]');a.wait_for_timeout(900);q=a.inner_text('#v h2')
        if q!=n:bad.append((n,q))
        if 'جاري الفتح' in tx(a):bad.append((n,'ما فتح'))
        if wide(a)>390:bad.append((n,wide(a)))
    ck('كل مربع عنوانه نفس اسمه ويفتح',not bad and len(N0)==8,(bad,len(N0)));hub();ck('الوجبات مخفية بالواجهة','وجبة' not in tx(a).replace('كل وجبة',''),tx(a))
    go=lambda k:(hub(),a.click(f'#v [data-sec={k}]'),a.wait_for_timeout(900))
    # إصدار مؤقت
    go('cdm');ck('ما تطلع فورمة قبل الاختيار',a.locator('#v form').count()==0);shot(a,'2');a.click('[data-ckw=t]');a.wait_for_timeout(200);a.click('[data-ckd=c]');a.wait_for_timeout(200);a.fill('#cav','3000');a.fill('#can','4');a.fill('#cas','محل سامي');shot(a,'3');a.click('#caf .main');a.wait_for_timeout(4500);ck('انصدرت وجبة',len([1 for k in h.db(a) if k.startswith('batches/')])==2,toast(a));ck('ملف الطباعة',a.locator('#cpb').count()==1);shot(a,'4')
    D=h.db(a);nw=[k for k,v in D.items() if k.startswith('cards/') and v['ser'].startswith('002')];ck('الأرقام مو مخزونة',len(nw)==4 and all(set(D[k])<={'ser','v','b','st','kd'} for k in nw),[D[k] for k in nw][:1]);ck('ولا بالموبايل',not re.search(r'(?<!\d)\d{14}(?!\d)',a.evaluate("JSON.stringify({...sessionStorage})+Object.keys(localStorage).filter(k=>k!=='db').map(k=>localStorage[k]).join()")))
    a.click('#cpb [data-ctb]');a.wait_for_timeout(1500);t=tx(a);ck('جدول الوجبة',a.inner_text('#v h2')=='جدول PDF' and 'الوجبة ٠٠٢'.replace('٠٠٢','002') in t and '٤ كارت' in t,t[:300]);nums=a.evaluate("[...document.querySelectorAll('.pt tbody tr')].length");ck('٤ سطور',nums==4,nums)
    a.click('[data-pdf=cdt]');a.wait_for_selector('[data-a=shcdt]',timeout=20000);b=a.evaluate("fetch(document.querySelector('#v a[download]').href).then(r=>r.arrayBuffer()).then(b=>btoa(Array.from(new Uint8Array(b),c=>String.fromCharCode(c)).join('')))");open(S+'t2.pdf','wb').write(base64.b64decode(b));ck('ملف الجدول',len(b)>4000);shot(a,'5')
    a.click('[data-ctf="b|"]');a.wait_for_timeout(300);t=tx(a);ck('كل الكارتات ١٠','١٠ كارت' in t,t[:300]);ck('وين دخل','نور حسين، زبون' in t and ph['c'] in t,t[:900]);a.click('[data-pdf=cdt]');a.wait_for_timeout(3000);b=a.evaluate("fetch(document.querySelector('#v a[download]').href).then(r=>r.arrayBuffer()).then(b=>btoa(Array.from(new Uint8Array(b),c=>String.fromCharCode(c)).join('')))");open(S+'t.pdf','wb').write(base64.b64decode(b));shot(a,'6');a.click('[data-ctf="k|p"]');a.wait_for_timeout(200);ck('دائم بس','٣ كارت' in tx(a));a.click('[data-ctf="s|n"]');a.wait_for_timeout(200);ck('دائم باقي','١ كارت' in tx(a),tx(a)[:300])
    # إصدار دائم
    go('cdm');a.click('[data-ckw=p]');a.wait_for_timeout(200);a.fill('#tzmn','3');shot(a,'7');a.click('#tzm .main');a.wait_for_timeout(6000);ck('دائم انصدر',len([1 for k in h.db(a) if k.startswith('tc/')])==6,toast(a));ck('ملف الدائم',a.locator('#tzpdf').count()==1)
    # البحث: ولا كارت غير المطلوب
    go('cdf')
    def find(q):a.fill('#cfq',q);a.click('#cff .main');a.wait_for_timeout(1100);return [x.split('،')[0].strip() for x in a.locator('#v .li').evaluate_all('l=>l.map(e=>e.innerText)')]
    shot(a,'8')
    for q,e in(('001-002',['001-002']),('M01-002',['M01-002']),('4444 5555',['M01-002']),(C,['001-001']),('نور',['M01-001','001-001']),(ph['c'],['M01-001','001-001']),('٠٠١-٠٠٣',['001-003']),('زينب',[])):
        x=find(q);ck('بحث '+q,x==e,(x,toast(a)))
    find('نور');shot(a,'9');a.locator('[data-tz^="opn|"]').first.click();a.wait_for_timeout(900);ck('يفتح الكارت','حركات البطاقة' in tx(a));a.click('[data-tz="cls|"]');a.wait_for_timeout(300);ck('يرجع للنتيجة',a.locator('#cff').count()==1)
    # الوجبات
    go('cdb');t=tx(a);ck('الوجبات','وجبة ٠٠٢' in t and 'وجبة M02' in t and 'M01-001' not in t,t[:600]);shot(a,'10');a.click('[data-cbo=B1]');a.wait_for_timeout(700);ck('كارتات الوجبة','نور حسين' in tx(a));a.click('[data-tz="bo|M01"]');a.wait_for_timeout(300);ck('كارتات دائمة','M01-002' in tx(a));shot(a,'11');a.click('[data-tz="hdb|M01"]');a.wait_for_timeout(700);ck('انخفت','وجبة M01' not in tx(a) and 'المخفية' in tx(a));a.click('[data-tz="fl|2"]');a.wait_for_timeout(200);ck('بالمخفية','M01' in tx(a));a.click('[data-tz="hdb|M01"]');a.wait_for_timeout(600)
    # طباعة وحفظ
    go('cdp');ck('ملف الوجبة بعده',a.locator('#cpb').count()==1);a.click('[data-tz="prb|M01"]');a.wait_for_timeout(5000);ck('ملف الدائم من جديد',a.locator('#tzpdf').count()==1 and '٣' in a.inner_text('#tzpdf'));shot(a,'12')
    # شحن دائم من مكانه
    bkf(a,'M01-003');a.fill('#tzav','7000');a.fill('#tznp','2468');a.click('[data-tz="add|1"]');a.wait_for_timeout(1000);ck('شحن الكارت الدائم',h.db(a,'tcm/66667777')['bal']==7000,toast(a))
    # بعد الفتح من جديد الأرقام ما تطلع
    a.reload();a.wait_for_timeout(1800);go('cdt');a.click('[data-ctf="k|t"]');a.wait_for_timeout(300);rows=a.evaluate("1");a.click('[data-pdf=cdt]');a.wait_for_timeout(3000);shot(a,'13')
    # المساعد ما يشوف
    hb=h.page('g');ck('المساعد',hb.locator('[data-sec=cards],[data-sec=cdm]').count()==0);ck('عرض',wide(a)<=390)
    end()
