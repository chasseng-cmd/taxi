from h import *
import base64
# الإدارة: «الأرصدة»، الزبائن بصفحة والسواق بصفحة، والشحن وياها
S='/tmp/p216_';I=lambda k:'u'+ph[k];tx=lambda g:g.inner_text('#v')
def shot(g,n):g.evaluate("document.querySelector('#toast').hidden=true;scrollTo(0,0)");g.wait_for_timeout(200);g.screenshot(path=S+n+'.png',full_page=True)
with P() as p:
    db=seed(plan=85,cards=True,tcOn=True);db['users/'+I('c')].update(cb=9000,cd=1000,bal=2500);db['users/'+I('m')].update(cb=3000,bal=0);db['users/'+I('d')].update(bal=700);db['drivers/'+I('d')]['cr']=12000;db['drivers/'+I('d2')]['cr']=1500
    db['dc/11112222']={'u':I('c'),'nm':'نور','r':'c'};db['dc/33334444']={'u':I('d'),'nm':'أبو علي','r':'d'}
    h=H(p,db);h.ask=True;a=h.page('a');a.wait_for_timeout(900);a.evaluate("window.confirm=t=>{window.__c=t;return true}")
    t=a.inner_text('.tile[data-sec=bal]');ck('المربع اسمه الأرصدة','الأرصدة' in t and 'شحن رصيد' not in tx(a),t);a.locator('.tile[data-sec=bal]').scroll_into_view_if_needed();a.screenshot(path=S+'0.png')
    op=lambda:(a.evaluate("document.querySelector('[data-nav=hub]').click()"),a.wait_for_timeout(300),a.click('.tile[data-sec=bal]'),a.wait_for_timeout(900));op();shot(a,'1');ck('العنوان',a.inner_text('#v h2')=='الأرصدة');ck('صفحتين',a.locator('#v [data-sec=balc]').count()==1 and a.locator('#v [data-sec=bald]').count()==1);ck('الأسماء مو بالواجهة','نور حسين' not in tx(a))
    a.click('[data-sec=balc]');a.wait_for_timeout(900);shot(a,'2');t=tx(a);ck('الزبائن',a.inner_text('#v h2')=='الزبائن' and 'نور حسين' in t and 'مهند' in t and 'أبو علي' not in t.replace('شخص',''),t[:700]);ck('المجموع','١٣٬٠٠٠' in t and '٢٬٥٠٠' in t,t[:200]);ck('الرصيد كامل','١٠٬٠٠٠' in t)
    vis=lambda:[x for x in a.locator('#bll tr[data-bl]').evaluate_all("l=>l.filter(e=>!e.hidden).map(e=>e.querySelector('b').innerText)")]
    def find(q):
        a.click('#blq');a.fill('#blq','');a.keyboard.insert_text(q);a.wait_for_timeout(250);return vis()
    for q,e in(('نور',['نور حسين']),('1111 2222',['نور حسين']),('١١١١٢٢٢٢',['نور حسين']),('زينب',[]),('مهند',['مهند'])):x=find(q);ck('بحث '+q,x==e,x)
    shot(a,'3');h.put(a,'config/main',{'zz':1});a.wait_for_timeout(500);ck('البحث ما ينمسح من التحديث',a.input_value('#blq')=='مهند' and vis()==['مهند'],(a.input_value('#blq'),vis()))
    a.locator('#bll tr:not([hidden]) .ac button').first.click();a.wait_for_timeout(500);ck('يفتح اسمه','مهند' in a.inner_text('#beb'));a.fill('#ben','10000');shot(a,'4');a.click('[data-be="1"]');a.wait_for_timeout(1500);ck('السؤال بيه الاسم والمبلغ','مهند' in a.evaluate('window.__c') and '١٠٬٠٠٠' in a.evaluate('window.__c'),a.evaluate('window.__c'));ck('انشحن',h.db(a,'users/'+I('m'))['cb']==13000,toast(a));ck('يبقى بنفس الصفحة',a.inner_text('#v h2')=='الزبائن')
    a.wait_for_timeout(1200);t=tx(a);ck('الرقم تحدث بالصفحة','١٣٬٠٠٠' in t,t[:500])
    a.click('[data-pdf=balc]');a.wait_for_selector('[data-a=shbalc]',timeout=20000);b=a.evaluate("fetch(document.querySelector('#v a[download]').href).then(r=>r.arrayBuffer()).then(b=>btoa(Array.from(new Uint8Array(b),c=>String.fromCharCode(c)).join('')))");open(S+'c.pdf','wb').write(base64.b64decode(b));ck('جدول الزبائن',len(b)>4000);a.evaluate("window.__sh=0;navigator.canShare=()=>true;navigator.share=async o=>{window.__sh=o.files[0].name};1");a.click('[data-a=shbalc]');a.wait_for_timeout(300);ck('حفظ أو إرسال يشتغل','taxi-balc' in str(a.evaluate('window.__sh')))
    a.click('[data-sec=""]');a.wait_for_timeout(700);ck('رجوع للأرصدة',a.inner_text('#v h2')=='الأرصدة');a.click('[data-sec=bald]');a.wait_for_timeout(900);shot(a,'5');t=tx(a);ck('السواق',a.inner_text('#v h2')=='السواق' and 'أبو علي' in t and 'نور حسين' not in t and '١٣٬٥٠٠' in t,t[:500]);ck('بحث المحفظة للسائق',find('33334444')==['أبو علي']);a.locator('#bll tr:not([hidden]) .ac button').first.click();a.wait_for_timeout(300);a.fill('#ben','5000');a.click('[data-be="1"]');a.wait_for_timeout(1500);ck('شحن سائق',h.db(a,'drivers/'+I('d'))['cr']==17000,toast(a))
    # الشحن القديم بعده: رقم محفظة واسم
    op();a.fill('#bsq','11112222');a.click('#bsf .gold');a.wait_for_timeout(900);ck('رقم المحفظة يلگى الشخص',a.locator('#beb').count()==1 and 'نور' in a.inner_text('#beb'),toast(a));a.click('[data-be="0"]');a.wait_for_timeout(300);ck('زر الكاميرا',a.locator('[data-bs=scan]').count()==1)
    a.evaluate("document.querySelector('[data-nav=bal]').click()");a.wait_for_timeout(500);ck('الشريط الجوّاني نفس الصفحة',a.inner_text('#v h2')=='الأرصدة')
    db2=h.db(a);h.put(a,'helpers/'+I('g'),{'name':'أبو','p':{'top':True,'sup':True}});g=h.page('g');g.wait_for_timeout(900);ck('المساعد ما يشوف الأرصدة',g.locator('[data-sec=bal],[data-sec=balc],[data-nav=bal]').count()==0);g.evaluate("()=>{const b=document.createElement('button');b.dataset.sec='balc';document.querySelector('#v').append(b);b.click()}");g.wait_for_timeout(600);ck('ولا بالرابط المباشر','نور حسين' not in tx(g),tx(g)[:200]);ck('عرض',wide(a)<=390);end()
