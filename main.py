import os
a=os.environ.get('MAKEFUN_INPUT_DIR','/input')
b=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
n=os.listdir(a)[0]
t=open(a+'/'+n).read().split()
u=open(b+'/'+n[:-2]+'out','w')
i=1
while t[i:]:
 r,c=map(int,t[i:i+2]);i+=2;w=c+1
 g='#'.join(t[i:i+r])+'#'*w;i+=r
 s,e=map(g.find,'SE')
 v=f={s};d=0
 while f and e not in f:
  f={y for x in f for y in(x-1,x+1,x-w,x+w)if'#'!=g[y]}-v;v|=f;d+=1
 print(-(e not in f)or d,file=u)
