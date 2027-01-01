from h import *
with P() as p:
    db=seed(plan=85,tcOn=True);db['config/main']['pays']=[{'n':'ماستر أو سوبر كي','a':'07801234567'},{'n':'نقداً للإدارة','a':''},{'n':'زين كاش','a':''},{'n':'مصرف FIB','a':''},{'n':'كي كارد','a':''},{'n':'ماستر كارد','a':''}]
    h=H(p,db);c=h.page('c');d=h.page('d');a=h.page('a');G=lambda:{x['n']:x for x in h.db(a,'config/main')['pays']}
    def opts(c):
        c.click('[data-nav=acc]');c.click('.wlc');c.wait_for_timeout(300);c.click('#v [data-pg=chg]');c.wait_for_timeout(700);c.click('[data-tpc=b]');c.wait_for_timeout(300);return c.inner_text('#v')
    t=opts(c);ck('بس الشغالة','07801234567' in t and 'نقد' not in t and 'زين كاش' not in t and 'FIB' not in t,t)
    a.locator('[data-sec=pay]').first.evaluate("e=>e.click()");a.wait_for_timeout(700);ck('عرض',wide(a)<=390,wide(a));ck('تسلسل',a.locator('.pyt tbody tr').count()==6 and a.inner_text('.pyt tbody tr:nth-child(6) td')=='٦');a.fill('#pya2','0780 111 2233');a.screenshot(path='/tmp/py1.png')
    a.click('[data-payt="3"]');a.wait_for_timeout(200);ck('يطلب الرقم','رقم حساب' in toast(a) and not G()['مصرف FIB'].get('on'),toast(a));ck('ما يضيع المكتوب',a.input_value('#pya2')=='0780 111 2233')
    a.fill('#pya3','4111 1111 1111 1111');a.click('[data-payt="3"]');a.wait_for_timeout(300);ck('رقم بطاقة مرفوض',not G()['مصرف FIB'].get('on'),toast(a))
    if not a.input_value('#pya2'):a.fill('#pya2','0780 111 2233')
    a.click('[data-payt="2"]');a.wait_for_timeout(600);ck('اشتغلت',G()['زين كاش']['a']=='07801112233' and G()['زين كاش']['on'],toast(a));a.wait_for_timeout(4600);a.screenshot(path='/tmp/py2.png')
    ck('طلعت للزبون','زين كاش' in opts(c));ck('طلعت للسائق','زين كاش' in opts(d))
    a.click('[data-payt="0"]');a.wait_for_timeout(500);ck('إيقاف ورقمها محفوظ',G()['ماستر أو سوبر كي']['on']==False and a.input_value('#pya0')=='07801234567',toast(a));ck('اختفت','07801234567' not in opts(c))
    a.click('[data-payt="0"]');a.wait_for_timeout(500);ck('رجعت',G()['ماستر أو سوبر كي']['on']);a.click('[data-payt="2"]');a.wait_for_timeout(400);a.click('[data-payt="1"]');a.wait_for_timeout(400);a.click('[data-payt="0"]');a.wait_for_timeout(400);ck('تبقى وحدة',G()['ماستر أو سوبر كي']['on'] and 'وحدة' in toast(a),toast(a));end()
