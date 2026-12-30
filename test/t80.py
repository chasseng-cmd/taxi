from h import *
with P() as p:
    h=H(p,seed());c=h.page('m');d=h.page('d');d.click('[data-a=on]');w(d,'متاح')
    def pr(a,b):
        NOM['sub']=a;c.evaluate("0");return c
    c.wait_for_timeout(800)
    exp={'الحيرة':'١٠٬٠٠٠','المشخاب':'١٥٬٠٠٠','ناحية القادسية':'٢٠٬٠٠٠','كربلاء':'٣٥٬٠٠٠','المناذرة':'٦٬٠٠٠','حي السعد':'٣٬٠٠٠','حي النصر':'٤٬٠٠٠'}
    for k,v in exp.items():
        c.select_option('[data-s=to]',k);c.wait_for_timeout(350);ck('النجف ← '+k,v in c.inner_text('.kl'),c.inner_text('.kl')[:60])
    ck('العرض',wide(c)<=390,wide(c))
    # رصيد ما يكفي لكربلاء
    h.put(c,'drivers/u'+ph['d'],{'cr':3000});c.select_option('[data-s=to]','كربلاء');c.wait_for_timeout(400);c.click('[data-a=order]');w(d,'راح عليك طلب');ck('سائق رصيده قليل ما ياخذ كربلاء',True);d.screenshot(path='/tmp/s1.png');w(c,'ماكو تكسي');c.click('[data-a=cancel]');c.wait_for_timeout(500)
    h.put(c,'drivers/u'+ph['d'],{'cr':5250});d.click('[data-a=off]');d.wait_for_timeout(200);d.click('[data-a=on]');d.wait_for_timeout(400)
    c.select_option('[data-s=to]','كربلاء');c.wait_for_timeout(400);c.click('[data-a=order]');d.wait_for_selector('[data-a=accept]');ck('برصيد كافي يوصله',True);d.click('[data-a=reject]');w(c,'ماكو تكسي');c.click('[data-a=cancel]');c.wait_for_timeout(300)
    NOM['sub']='المناذرة';c.reload();c.wait_for_selector('.kl');c.wait_for_timeout(900)
    for k,v in {'الحيرة':'٤٬٠٠٠','المشخاب':'٨٬٠٠٠','ناحية القادسية':'١٢٬٠٠٠','المناذرة':'٢٬٥٠٠','حي السعد':'٦٬٠٠٠'}.items():
        c.select_option('[data-s=to]',k);c.wait_for_timeout(350);ck('المناذرة ← '+k,v in c.inner_text('.kl'),c.inner_text('#v')[:200])
    d.reload();d.wait_for_selector('[data-a=on]');d.click('[data-a=on]');d.wait_for_timeout(500);c.select_option('[data-s=to]','المناذرة');c.wait_for_timeout(400);c.click('[data-a=order]');d.wait_for_selector('[data-a=accept]');t=[v for v in h.trips(c).values() if v['status']=='search'][0];ck('نسبة داخل المناذرة',t['com']==15 and t['fare']==2500,str(t['com']))
    a=h.page('a');a.click('.mg [data-sec=price]');a.wait_for_timeout(300);a.screenshot(path='/tmp/s2.png',full_page=True);a.fill('[data-fix="النجف|كربلاء"]','40000');a.press('[data-fix="النجف|كربلاء"]','Tab');a.wait_for_timeout(300);ck('تعديل السعر',h.db(a,'config/main')['fix']['النجف|كربلاء']==40000);ck('عرض الإدارة',wide(a)<=390,wide(a))
    end()
