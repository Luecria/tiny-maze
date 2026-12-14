from glob import*
p,=glob('/input/*.in');t=open(p).read().split();o=open('/output/'+p[7:-2]+'out','w');i=1
while i<len(t):
 r,w=map(int,t[i:i+2]);w+=1;i+=2;g='#'*w+'#'.join(t[i:i+r])+'#'*w;i+=r;f={g.find('S')};v=f;e=g.find('E');d=0
 while f and e not in f:
  f={j for x in f for j in(x+1,x-1,x+w,x-w)if g[j]!='#'}-v;v|=f;d+=1
 print(f and d or-1,file=o)
