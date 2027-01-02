# الرقم السري: يتغير بالقديم، والناسي يطلب من الإدارة ويتصفر. والدفعات: ما تتكرر وتنمسح
from h import *
S='/tmp/p206_';I=lambda k:'u'+ph[k]
def go(g,a):g.evaluate("a=>{document.activeElement?.blur();const b=document.createElement('button');Object.assign(b.dataset,a);document.querySelector('#v').append(b);b.click();b.remove()}",a);g.wait_for_timeout(700)
def pin(g,**k):
    for i,v in k.items():g.fill('#'+i,v)
    g.click('#brn .main');g.wait_for_timeout(900)
with P() as p:
    db=seed(plan=85,cards=True);db['users/'+I('c')].update(cb=20000);db['upin/'+I('c')]={'c':'7391','n':0,'g':'','by':'','at':TS(now()-9e8),'tr':''}
    h=H(p,db);c=h.page('c');a=h.page('a');U='upin/'+I('c')
    go(c,{'tz':'br:go|upn'});c.wait_for_timeout(500);ck('يطلب الحالي والجديد، بدون كلمة المرور',c.locator('#brn0').count()==1 and c.locator('#brn1').count()==1 and c.locator('#brnp').count()==0,c.inner_text('#v'));c.screenshot(path=S+'pin1.png')
    pin(c,brn0='1111',brn1='2580',brn2='2580');ck('الحالي غلط ينرفض','غلط' in toast(c) and h.db(c,U)['c']=='7391',toast(c));ck('الجديد باقي بالخانة',c.input_value('#brn1')=='2580' and c.input_value('#brn0')=='',(c.input_value('#brn1'),c.input_value('#brn0')))
    pin(c,brn0='7391',brn1='2580',brn2='2580');ck('تغير',h.db(c,U)['c']=='2580' and h.db(c,U)['n']==0,(toast(c),h.db(c,U)))
    # ناسي: ٥ محاولات غلط وينقفل
    go(c,{'tz':'br:go|upn'});
    for i in range(5):pin(c,brn0='111'+str(i),brn1='9630',brn2='9630')
    pin(c,brn0='2580',brn1='9630',brn2='9630');ck('انقفل بعد ٥','مقفول' in toast(c) and h.db(c,U)['c']=='2580',toast(c))
    c.click('#brn [data-tz="br:pf|f"]');c.wait_for_timeout(400);ck('صفحة النسيان',c.locator('[data-tz="br:pfs|"]').count()==1);c.screenshot(path=S+'pin2.png');c.click('[data-tz="br:pfs|"]');c.wait_for_timeout(900);ck('وصل طلبه','طلبك وصل' in c.inner_text('#v'),c.inner_text('#v')[:200]);c.screenshot(path=S+'pin3.png')
    a.wait_for_timeout(500);go(a,{'sec':'wait'});ck('الإدارة تشوف الطلب',a.locator('[data-pnok]').count()>=1,a.inner_text('#v')[:400])
    if a.locator('[data-pnok]').count():a.locator('[data-pnok]').first.scroll_into_view_if_needed();a.screenshot(path=S+'pin4.png');a.locator('[data-pnok]').first.click();a.wait_for_timeout(1000)
    y=h.db(a,U);ck('تصفر',y['c']=='' and y['n']==9,(toast(a),y));ck('راح الطلب من الإدارة',a.locator('[data-pnok]').count()==0);ck('وصله الرد','انمسح رقمك' in h.db(a,'support/'+I('c'))['msgs'][-1]['t'])
    ck('ما يندفع بالرقم المصفر',c.evaluate("async u=>{const F=await import('https://www.gstatic.com/firebasejs/13.5.1/firebase-firestore.js');try{await F.updateDoc(F.doc(F.getFirestore(),'upin',u),{n:10,g:'1111',by:u,at:F.serverTimestamp(),tr:''});return 'OK'}catch(e){return e.code}}",I('c'))=='permission-denied')
    go(c,{'tz':'br:go|upn'});c.wait_for_timeout(500);ck('يختار الجديد بس، بدون كلمة مرور',c.locator('#brn0,#brnp').count()==0 and c.locator('#brn1').count()==1,c.inner_text('#v'));c.screenshot(path=S+'pin5.png');pin(c,brn1='9630',brn2='9630');ck('رقمه الجديد انحفظ',h.db(c,U)['c']=='9630' and h.db(c,U)['n']==0,(toast(c),h.db(c,U)));ck('الرصيد مثل ما هو',h.db(c,'users/'+I('c'))['cb']==20000)
    # الدفعات
    B=lambda:{k:v for k,v in h.db(a).items() if k.startswith('batches/')};C=lambda:{k:v for k,v in h.db(a).items() if k.startswith('cards/')}
    go(a,{'sec':'cdm'});a.wait_for_timeout(500);a.click('[data-ckw=t]');a.wait_for_timeout(300);sec=a.locator('#caf').count()
    if not sec:
        import re
        for q in sorted(set(re.findall(r'data-sec="([a-z0-9]+)"',(open(APP+'app.js',encoding='utf8').read()+open(APP+'admin.js',encoding='utf8').read())))):
            go(a,{'sec':q})
            if a.locator('#caf').count():break
    a.wait_for_timeout(600);a.click('[data-ckd=d]');a.wait_for_timeout(200);a.fill('#cav','5000');a.fill('#can','3');a.fill('#cas','محل النور');a.click('#caf .main');a.wait_for_timeout(2500);ck('دفعة وحدة',len(B())==1 and len(C())==3,(toast(a),B()))
    for _ in range(3):a.click('#caf .main');a.wait_for_timeout(600)
    ck('الضغط المكرر ما يسوي قوائم',len(B())==1,(len(B()),toast(a)));a.screenshot(path=S+'b1.png')
    a.click('[data-a=cpag]');a.wait_for_timeout(2500);ck('ثانية بطلبه بس',len(B())==2 and len(C())==6,(len(B()),toast(a)))
    k=[x for x in C() if C()[x]['ser'].startswith('001')][0];h.put(a,k,{'st':'used','name':'أبو علي','to':'d','by':I('d'),'ut':TS(now())})
    a.wait_for_timeout(3500);go(a,{'sec':'cdb'});a.wait_for_timeout(700);a.wait_for_timeout(300);a.screenshot(path=S+'b2.png');ids=[x.get_attribute('data-cbdel') for x in a.locator('[data-cbdel]').all()]
    for i in ids:a.click(f'[data-cbdel="{i}"]');a.wait_for_timeout(1000)
    ck('انمسحن من القائمة',a.locator('[data-cbdel]').count()==0,toast(a));ck('المستعمل باقي بالسجل بس',list(C())==[k],C());ck('رقم الدفعة ما ينعاد',h.db(a,'config/main').get('cbNo')==2);a.screenshot(path=S+'b3.png')
    go(a,{'sec':'cdm'});a.click('[data-ckd=d]');a.wait_for_timeout(200);a.fill('#cav','5000');a.fill('#can','1');a.click('#caf .main');a.wait_for_timeout(2500);ck('الجديدة رقمها ٣',[v['no'] for v in B().values() if not v.get('hid')]==[3],B())
    end()
