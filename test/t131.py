from h import *
with P() as p:
    db=seed(plan=85,tcOn=True,cards=True);h=H(p,db)
    for k in 'cmd':
        c=h.page(k);c.click('[data-nav=acc]');c.click('[data-a=about]');c.wait_for_timeout(300);t=c.inner_text('#v');ck(k,'المحفظة والكارتات' in t and 'كارت مشوار دائم' in t and '١٠٪' in t and wide(c)<=390,t[-900:]);c.locator('h3',has_text='المحفظة والكارتات').scroll_into_view_if_needed();c.screenshot(path='/tmp/ab_%s.png'%k)
    d=h.page('d');d.click('[data-nav=acc]');d.click('[data-pg=dtips]');ck('تعليمات السائق','المحفظة والكارتات' in d.inner_text('#v'))
    h.fold=True;a=h.page('a');a.click('[data-fold=set]>summary');a.click('[data-sec=gde]');a.wait_for_timeout(400);n=a.locator('details.fold').count();ck('مواضيع',n==13,n);a.click('[data-fold=h2]>summary');a.wait_for_timeout(200);a.screenshot(path='/tmp/ab_a.png');ck('عرض',wide(a)<=390)
    S=a.evaluate("[...document.querySelectorAll('details.fold [data-sec]')].map(e=>e.dataset.sec)")
    for s in dict.fromkeys(S):
        a.evaluate("s=>[...document.querySelectorAll('details.fold [data-sec]')].find(e=>e.dataset.sec===s).click()",s);a.wait_for_timeout(500);ck('يفتح '+s,a.locator('#sec-'+s).count()==1);a.click('[data-sec=""]');a.wait_for_timeout(200);None if a.locator('#sec-gde').count() else a.click('[data-sec=gde]') if a.locator('[data-sec=gde]').is_visible() else (a.click('[data-fold=set]>summary'),a.click('[data-sec=gde]'));a.wait_for_timeout(200)
    end()
