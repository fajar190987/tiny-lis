from bisect import*
import os
f,=os.listdir('/input');a=[*map(int,open('/input/'+f).read().split())];i=1;o=''
while i<len(a):
 d=[]
 for x in a[i+1:i+a[i]+1]:
  j=bisect_left(d,x);d[j:j+1]=x,
 i+=a[i]+1;o+=f'{len(d)}\n'
open('/output/'+f[:-2]+'out','w').write(o)
