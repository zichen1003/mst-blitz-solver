import os
I=os.environ.get('MAKEFUN_INPUT_DIR','/input')
O=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
d=os.listdir(I)[0]
os.makedirs(O,exist_ok=True)
t=map(int,open(I+'/'+d,'rb').read().split())
n=next(t);m=next(t)
e=[(w,u,v) for u,v,w in zip(t,t,t)]
e.sort()
p=list(range(n))
s=[1]*n
tot=0
c=0
for w,u,v in e:
    a=u
    while p[a]!=a:
        p[a]=p[p[a]]
        a=p[a]
    b=v
    while p[b]!=b:
        p[b]=p[p[b]]
        b=p[b]
    if a!=b:
        if s[a]<s[b]:
            a,b=b,a
        p[b]=a
        s[a]+=s[b]
        tot+=w
        c+=1
        if c==n-1:
            break
open(O+'/'+d[:-3]+'.out','w').write(str(tot if c==n-1 else -1)+'\n')
