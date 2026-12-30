from h import *
import re
# كلمة سائق وسائقة: الإملاء، والمؤنث إذا السائقة امرأة، وما ينكسر سطر بسببها
OLD='ساي'+'ق'
MEAS="""old=>{const o=[];for(const e of document.querySelectorAll('body *')){if(!e.childNodes.length||!e.offsetParent)continue;const n=[...e.childNodes].filter(x=>x.nodeType===3&&/سائق/.test(x.data));if(!n.length)continue;const t=n.map(x=>x.data),h=e.offsetHeight,cut=e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).overflow!=='visible';n.forEach(x=>x.data=x.data.replace(/سائق/g,old));const h2=e.offsetHeight;n.forEach((x,i)=>x.data=t[i]);if(cut||h!==h2)o.push((cut?'مقصوص ':'سطر زايد ')+t.join('').trim().slice(0,60))}return o}"""
bad=[];S='/tmp/p192_'
def look(g,n,shot=0):
    t=g.inner_text('body');ck('إملاء '+n,OLD not in t);bad.extend(n+': '+x for x in g.evaluate(MEAS,OLD));ck('عرض '+n,wide(g)<=390,wide(g))
    if shot:g.screenshot(path=S+n+'.png',full_page=shot==2)
    return t
with P() as p:
    I=lambda k:'u'+ph[k];db=seed();db['drivers/'+I('d')].update(cr=50000)
    db['users/'+I('d2')].update(name='أم علي',g='f');db['drivers/'+I('d2')].update(name='أم علي',fem=True,fw=False,cr=50000,phone='')
    h=H(p,db);h.keep=True;c=h.page('c');look(c,'الرئيسية');e=h.page('d2');look(e,'شاشة السائقة');e.click('[data-a=on]');w(e,'متاح')
    c.wait_for_timeout(600)
    if c.locator('[data-want=f]').count():c.locator('[data-want=f]').first.click()
    c.select_option('[data-s=to]','حي السعد');c.wait_for_timeout(500);look(c,'اختيار',1);c.click('[data-a=order]');e.wait_for_selector('[data-a=accept]');e.click('[data-a=accept]');w(c,'أم علي');c.wait_for_timeout(500)
    t=look(c,'بالطريق',1);m=re.findall(r'(?:ال|لل|بال)سائق(?!ة)[^\n]{0,40}',t);ck('مؤنث بالطريق',not m,m);ck('السائقة مذكورة','سائقة' in t)
    c.evaluate("document.querySelectorAll('details').forEach(x=>x.open=true)");c.wait_for_timeout(200);look(c,'بالطريق_كامل',2)
    if c.locator('[data-pg=pay1],[data-a=pyo]').count():c.locator('[data-pg=pay1],[data-a=pyo]').first.click();c.wait_for_timeout(400);t=look(c,'الدفع');m=re.findall(r'(?:ال|لل|بال)سائق(?!ة)[^\n]{0,40}',t);ck('مؤنث الدفع',not m,m);c.reload();c.wait_for_timeout(1500)
    e.click('[data-step=here]');c.wait_for_timeout(1200);t=look(c,'وصلت');m=re.findall(r'(?:ال|لل|بال)سائق(?!ة)[^\n]{0,40}',t);ck('مؤنث وصلت',not m,m)
    if c.locator('[data-a=ak]').count():c.locator('[data-a=ak]').first.click();c.wait_for_timeout(400)
    if c.locator('.pinb b').count():e.fill('#pinv',c.inner_text('.pinb b'));e.click('#pinf .main')
    e.wait_for_selector('[data-step=done]');c.wait_for_timeout(600);t=look(c,'بالرحلة');m=re.findall(r'(?:ال|لل|بال)سائق(?!ة)[^\n]{0,40}',t);ck('مؤنث بالرحلة',not m,m)
    e.click('[data-step=done]');c.wait_for_timeout(1200);t=look(c,'خلصت',1);m=re.findall(r'(?:ال|لل|بال)سائق(?!ة)[^\n]{0,40}',t);ck('مؤنث خلصت',not m,m)
    ck('حالة الأجرة مؤنثة','السائقة' in t,t[:400])
    # الصفحات الباقية: زبونة، سائقة، سائق (الإدارة بملف t193). ONLY يشغل وحدة منها بس، حتى تمشي سوة
    ONLY=os.environ.get('ONLY','')
    for t in h.trips(c):h.put(c,t,{'status':'closed','paid':'ok'})
    c.reload();e.reload();c.wait_for_timeout(1500)
    d=h.page('d')
    for g,n in((c,'زبونة'),(e,'سائقة'),(d,'سائق')):
        if ONLY and n!=ONLY:continue
        g.wait_for_timeout(500);g.evaluate("document.querySelector('[data-nav=acc]').click()");g.wait_for_timeout(500);t=look(g,'حسابي_'+n,1)
        if n!='زبونة':ck('صفة '+n,g.inner_text('.rtag')==n,g.inner_text('.rtag'))
        for k in g.evaluate("[...new Set([...document.querySelectorAll('#v [data-pg]')].map(x=>x.dataset.pg))]"):
            q=g.locator(f'#v [data-pg="{k}"]')
            if not q.count():continue
            q.first.evaluate('x=>x.click()');g.wait_for_timeout(350);look(g,n+'_'+k);g.evaluate("document.querySelector('[data-nav=acc]').click()");g.wait_for_timeout(250)
    print('\n'.join(sorted(set(bad))));ck('ماكو سطر انكسر أو انقص',not bad,len(bad))
end()
