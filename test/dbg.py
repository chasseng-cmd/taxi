s=open('run40.py').read();s=s.replace("w=lambda g,t:g.wait","w=lambda g,t:(print('W',t,'|',g.inner_text('#v')[:200].replace(chr(10),' '),er) or 1) and g.wait",1);exec(compile(s,'run40.py','exec'))
