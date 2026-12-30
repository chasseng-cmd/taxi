from h import *
# كلام النسخ يطابق الزر، وإذا ما انتسخ ينكال الصدق
I=lambda k:'u'+ph[k]
with P() as p:
    db=seed(plan=85,crOn=True);h=H(p,db);h.x.add_init_script("navigator.clipboard.writeText=async t=>{if(window.__no)throw 0;window.__cp=t}")
    c=h.page('c');c.wait_for_timeout(900)
    def go(t,v='X1'):
        c.evaluate("([t,v])=>{document.querySelector('#zz')?.remove();const b=document.createElement('button');b.id='zz';b.dataset.copy=v;b.textContent=t;document.querySelector('#v').append(b);b.click()}",[t,v]);c.wait_for_timeout(250);return toast(c)
    for t,w in(('نسخ الرمز','تم نسخ الرمز.'),('نسخ الرابط','تم نسخ الرابط.'),('نسخ الرقم','تم نسخ الرقم.'),('نسخ الرسالة','تم نسخ الرسالة.'),('نسخ','تم النسخ.')):q=go(t);ck(t,q==w and c.evaluate('window.__cp')=='X1',q)
    c.evaluate("window.__no=1;document.execCommand=()=>false");q=go('نسخ الرمز');ck('ما انتسخ: يگولها','ما انتسخ' in q and 'تم' not in q,q)
    c.evaluate("document.execCommand=()=>true");q=go('نسخ الرمز');ck('طريقة ثانية للنسخ',q=='تم نسخ الرمز.',q);end()
