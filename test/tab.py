from h import *
with P() as p:
    h=H(p,seed(plan=85,crOn=True))
    for k in 'cd':
        c=h.page(k);c.click('[data-nav=acc]');c.click('[data-a=about]');c.wait_for_timeout(400);t=c.inner_text('#v');ck(k,'لطلب التكسي، للرجال' in t and 'نجف' not in t and 'مناذر' not in t,re.findall('.{20}(?:نجف|مناذر).{20}',t) if 're' in globals() else '')
        if k=='c':c.evaluate("scrollTo(0,0)");c.wait_for_timeout(300);c.screenshot(path='/home/claude/pdf/166/4 التعليمات.png')
end()
