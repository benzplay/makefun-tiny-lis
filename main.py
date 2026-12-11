from bisect import*
import os
i=os.listdir('/input')[0];a=map(int,open('/input/'+i).read().split());next(a);o=[]
for n in a:
 d=[]
 for x in[next(a)for _ in[0]*n]:
  j=bisect_left(d,x);d[j:j+1]=x,
 o+=len(d),
open('/output/'+i[:-2]+'out','w').write('\n'.join(map(str,o)))
