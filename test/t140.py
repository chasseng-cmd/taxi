from h import *
with P() as p:
    db=seed(plan=85,crOn=True,cbOn=True,tcOn=True);db['rv/85']={}
    db['dc/11112222']={'u':'u'+ph['d'],'nm':'أبو علي','r':'d'};db['dc/33334444']={'u':'u'+ph['c'],'nm':'نور','r':'c'}
    for i,u in(('55556666','u'+ph['c']),('77778888','')):db['tc/'+i]={'ser':'M01-00'+i[0],'k':'g','st':'on','u':u,'np':False,'d':False,'dn':'نور' if u else '','at':TS(now())};db['tcm/'+i]={'bal':0,'lx':''};db['tcp/'+i]={'c':'5555','nm':'','ph':'','n':0,'g':'','by':'','at':TS(0)}
    h=H(p,db);a=h.page('a');a.wait_for_timeout(500)
    def op():a.evaluate("document.querySelector('[data-sec=\"\"]')?.click()");a.wait_for_timeout(300);a.locator('.tile[data-sec=bal]').evaluate('e=>e.click()');a.wait_for_timeout(700);a.evaluate("document.querySelector('[data-be=\"0\"]')?.click()");a.wait_for_timeout(200)
    def q(v):a.fill('#bsq',v);a.click('#bsf .gold');a.wait_for_timeout(700)
    op();a.screenshot(path='/tmp/bs1.png');ck('عرض',wide(a)<=390)
    for v,n in(('1111 2222','أبو علي'),('٣٣٣٣٤٤٤٤','نور حسين'),(ph['c'],'نور حسين'),('حسن','أبو حسن')):op();q(v);ck('يلگه '+v,'رصيد '+n in (a.inner_text('#beb') if a.locator('#beb').count() else ''),toast(a))
    op();q('55556666');ck('رقم الكارت الدائم يدله على صفحته','كارت دائم' in toast(a) and a.locator('#sec-balk').count()==1,toast(a));a.screenshot(path='/tmp/bs1b.png');a.evaluate("(()=>{const b=document.createElement('button');b.dataset.sec='';document.querySelector('#v').append(b);b.click()})()");a.wait_for_timeout(500)
    op();q('أبو');ck('قائمة أسماء',a.locator('#bsf ~ button').count()>=2 );a.screenshot(path='/tmp/bs2.png')
    op();q('99990000');ck('غلط',a.locator('#beb').count()==0,toast(a));op();q('1234567');ck('ناقص','مو كامل' in toast(a),toast(a))
    op();q('11112222');a.screenshot(path='/tmp/bs3.png');a.fill('#ben','10000');a.click('[data-be="1"]');a.wait_for_timeout(500)
    if h.db(a,'drivers/u'+ph['d'])['cr']!=30000:a.wait_for_timeout(1200)
    ck('انشحن السائق',h.db(a,'drivers/u'+ph['d'])['cr']==30000,str(h.db(a,'drivers/u'+ph['d'])['cr'])+toast(a))
    op();q('77778888');a.wait_for_timeout(600);ck('كارت جديد ينفتح','M01-007' in a.inner_text('#v'),toast(a))
    c=h.page('c');c.locator('[data-nav=win],[data-nav=inv],nav button:nth-child(4)').first.click();c.wait_for_timeout(500);ck('نص الدعوة','تدعيه إنت بنفسك' in c.inner_text('#v'))
    end()
