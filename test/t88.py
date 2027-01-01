from h import *
with P() as p:
    db=seed(plan=85);h=H(p,db);a=h.page('a');a.locator('.mg [data-sec=net]').click();a.wait_for_timeout(500);t=a.locator('table.pt.adt').last;t.scroll_into_view_if_needed();a.wait_for_timeout(200);a.screenshot(path='/tmp/n1.png')
    b=t.evaluate("t=>[...t.querySelectorAll('tr')].map(r=>{const q=r.getBoundingClientRect();return[q.top,q.bottom]})");ck('السطور ما تتداخل',all(b[i][1]<=b[i+1][0]+1 for i in range(len(b)-1)),b)
    # فحص كل صفحات الإدارة: أي نصوص متداخلة
    S=['balk','cost','rep','drv','reg','price','hood','prize','bal','tree','net','secu','promo','cards','set','help','hlp']
    for s in S:
        a.click('[data-nav=hub]');x=a.locator(f'.mg [data-sec={s}],.tg [data-sec={s}]')
        if not x.count():continue
        x.first.click();a.wait_for_timeout(600);n=a.evaluate("""()=>{const o=[];for(const t of document.querySelectorAll('#v table')){const r=[...t.rows].filter(x=>x.offsetHeight).map(x=>x.getBoundingClientRect());for(let i=1;i<r.length;i++)if(r[i].top<r[i-1].bottom-2)o.push(t.className)}return o}""");ck('صفحة '+s,not n and wide(a)<=390,n)
    end()
