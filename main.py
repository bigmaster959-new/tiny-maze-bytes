from os import*;del open;e=getenv;chdir(e('MAKEFUN_INPUT_DIR','/input'));f,=listdir();a=open(f).read().split()[::-1];p=a.pop;p();o=''
while a:
 r=int(p());w=int(p())+1;g='#'.join(p()for _ in[0]*r)+'#'*w;s={g.find('S')};v=s;d=0;t=g.find('E')
 while t not in s and s:s={x+y for x in s for y in(1,-1,w,-w)if g[x+y]>'#'}-v;v|=s;d+=1
 o+=f'{d if s else-1}\n'
chdir(e('MAKEFUN_OUTPUT_DIR','/output'));open(f[:-2]+'out','w').write(o)
