from h import *
with P() as p:
    db=seed();h=H(p,db);c=h.page('c');c.wait_for_timeout(700);D=[];c.on('dialog',lambda d:(D.append(d.message)));
    G=lambda:c.locator('[data-a=glink]').inner_text().replace('\n',' ')
    c.click('[data-nav=acc]');c.wait_for_timeout(300);print(G());c.click('[data-a=glink]');c.wait_for_timeout(600);ck('مربوط','✓' in G(),G());n=len(D)
    c.click('[data-a=glink]');c.wait_for_timeout(400);t=c.inner_text('#v');ck('ماكو سؤال فك',len(D)==n,D);ck('صفحة الحالة','مربوط وجاهز' in t,t[:200]);c.screenshot(path='/tmp/wm/gl.png')
    c.click('[data-nav=acc]');c.wait_for_timeout(300);ck('بعده مربوط','✓' in G())
    c.click('[data-a=glink]');c.wait_for_timeout(300);c.once('dialog',lambda d:0);c.click('[data-a=gchg]');c.wait_for_timeout(500);print(D);t=c.inner_text('#v');ck('تغيير','انشال' in t,t[:150]);c.click('#v [data-a=glink]');c.wait_for_timeout(500);ck('يرجع يربط','مربوط وجاهز' in c.inner_text('#v'));end()
