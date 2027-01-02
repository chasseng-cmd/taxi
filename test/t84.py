from h import *
import datetime
with P() as p:
    db=seed();db['drivers/u'+ph['d']].update(cr=50000,photo='');h=H(p,db);c=h.page('c');d=h.page('d');a=h.page('a')
    c.wait_for_timeout(500);ck('ثلاث خدمات',c.locator('[data-svc]').count()==3);c.screenshot(path='/tmp/s1.png')
    # السائق يدخل القائمة
    d.wait_for_timeout(500);d.click('[data-bk="dir|"]');d.wait_for_timeout(500);ck('السائق بالقائمة',h.db(d,'dir/u'+ph['d']) is not None,toast(d))
    # حجز
    c.click('[data-svc=b]');c.wait_for_timeout(700);c.select_option('[data-s=to]','المشخاب');c.wait_for_timeout(500);c.fill('[data-px=who]','أمي');c.fill('[data-px=wph]','07801112233')
    t=lambda hh:c.evaluate("h=>{const d=new Date(Date.now()+h*36e5),p=n=>String(n).padStart(2,'0');return `${d.getFullYear()}-${p(d.getMonth()+1)}-${p(d.getDate())}T${p(d.getHours())}:${p(d.getMinutes())}`}",hh)
    c.fill('[data-px=at]',t(1));c.press('[data-px=at]','Tab');c.wait_for_timeout(600);c.click('[data-a=book]');c.wait_for_timeout(300);ck('ساعة ما تكفي','٣ ساعات' in toast(c),toast(c))
    c.fill('[data-px=at]',t(5));c.press('[data-px=at]','Tab');c.wait_for_timeout(600);c.click('.bks');c.wait_for_selector('[data-bkv]');c.click('[data-bkv]');c.wait_for_timeout(300);c.click('.main[data-bkd]');c.wait_for_timeout(400);c.screenshot(path='/tmp/s2.png',full_page=True);c.click('[data-a=book]');c.wait_for_timeout(900);B=[k for k in h.db(c) if k.startswith('bk/')];ck('انحجز',len(B)==1,toast(c));b=B[0]
    w(d,'هذا الحجز إلك بالاسم');ck('الرقم مو ظاهر قبل القبول','07801112233' not in d.inner_text('#v').replace(' ',''));d.click('[data-bk^=ok]');d.wait_for_timeout(800);w(c,'السائق قبل الحجز');c.screenshot(path='/tmp/s3.png',full_page=True);ck('الرقم ظهر بعد القبول','07801112233' in d.inner_text('#v').replace(' ',''));d.screenshot(path='/tmp/s4.png',full_page=True)
    ck('ما يبديها هسه',d.locator('[data-bk^=go]').count()==0)
    h.put(c,b,{'when':TS(now()+40*60000)});w(c,'بعده ما أكد');a.wait_for_timeout(500);a.locator('[data-sec=wait]').last.click();a.wait_for_timeout(400);ck('تنبيه الإدارة','حجوزات تحتاجك' in a.inner_text('#v'));a.screenshot(path='/tmp/s5.png',full_page=True)
    d.wait_for_timeout(300);d.click('[data-bk^=sure]');w(c,'أكد إنه جاي');d.click('[data-bk^=go]');d.wait_for_timeout(900);print('T:',toast(d),er,d.evaluate('window.__deny'));d.wait_for_selector('[data-step=here]',timeout=8000);ck('بدت الرحلة عند السائق',True);w(c,'التكسي بالطريق');ck('رقم الاتصال بالرحلة','07801112233' in d.inner_text('#v').replace(' ',''));d.click('[data-step=here]');w(c,'رمز بدء');d.fill('#pinv',c.inner_text('.pinb b'));d.click('#pinf .main');d.click('[data-step=done]');d.wait_for_timeout(500);ck('نسبة الحجز',h.db(d,'drivers/u'+ph['d'])['cr']==47750,str(h.db(d,'drivers/u'+ph['d'])['cr']));c.click('[data-a=close]');c.wait_for_timeout(500)
    # غراض
    d.wait_for_timeout(600);print('D0',d.inner_text('#v')[:150].replace(chr(10),' '))
    if d.locator('[data-a=off]').count():d.click('[data-a=off]');d.wait_for_timeout(300)
    if d.locator('[data-a=on]').count():d.click('[data-a=on]');d.wait_for_timeout(1500);print('D1',d.inner_text('#v')[:150].replace(chr(10),' '),toast(d),d.evaluate('window.__deny'),h.db(d,'drivers/u'+ph['d']))
    c.click('[data-svc=p]');c.wait_for_timeout(300);c.select_option('[data-s=to]','حي السعد');c.wait_for_timeout(400);c.click('[data-a=order]');c.wait_for_timeout(300);ck('لازم يكتب الغراض','شنو الغراض' in toast(c),toast(c));c.fill('[data-px=w]','مسواك البيت، كيسين');c.fill('[data-px=rn]','أم علي');c.fill('[data-px=rp]','07802223344');c.press('[data-px=rp]','Tab');c.wait_for_timeout(500);c.click('[data-pby=r]');c.wait_for_timeout(200);c.screenshot(path='/tmp/s6.png',full_page=True);c.click('[data-a=order]');c.wait_for_timeout(900);print('T:',toast(c),'|',c.inner_text('#v')[:80],'|',d.inner_text('#v')[:120],er,c.evaluate('window.__deny'),[k for k in h.db(c) if k.startswith('live')]);d.wait_for_selector('[data-a=accept]',timeout=9000);ck('طلب غراض','مسواك البيت' in d.inner_text('#v'));d.click('[data-a=accept]');d.click('[data-step=here]');w(c,'رمز بدء');d.set_input_files('#ppf',T+'ph.jpg');d.wait_for_timeout(800);ck('صورة الغراض للزبون',c.locator('img.carimg').count()==1,toast(d));d.screenshot(path='/tmp/s7.png',full_page=True);d.fill('#pinv',c.inner_text('.pinb b'));d.click('#pinf .main');w(d,'سلمت الغراض');d.click('[data-step=done]');w(c,'الحمد لله');c.click('[data-a=close]');c.wait_for_timeout(500);ck('رجع للتكسي',c.locator('[data-svc=t]').get_attribute('aria-pressed')=='true')
    a.click('[data-nav=hub]');a.click('.mg [data-sec=bk]');a.wait_for_timeout(300);ck('قسم الحجوزات','بدت الرحلة' in a.inner_text('#v'))
    for g in(a,c,d):ck('العرض',wide(g)<=390,wide(g))
    end()
