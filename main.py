import os,sys
from math import gcd,prod,isqrt
C={}
def P(n):
 d=n-1;s=(d&-d).bit_length()-1;d>>=s
 for a in 2,3,5,7,11,13,17,19,23,29,31,37:
  x=pow(a,d,n)
  if x in(1,n-1):continue
  for _ in range(s-1):
   x=x*x%n
   if x+1==n:break
  else:return 0
 return 1
def R(n):
 c=1
 while 1:
  y,r,q,g=2,1,1,1
  while g<2:
   x=y
   for _ in range(r):y=(y*y+c)%n
   k=0
   while k<r and g<2:
    s=y
    for _ in range(min(128,r-k)):y=(y*y+c)%n;q=q*(x-y)%n
    g=gcd(q,n);k+=128
   r*=2
  if g<n:return g
  g=1
  while g<2:s=(s*s+c)%n;g=gcd(x-s,n)
  if g<n:return g
  c+=1
def F(n,d):
 r=isqrt(n)
 if r*r==n and n>1:F(r,d);F(r,d);return
 for p in range(2,1000):
  while n%p<1:d[p]=d.get(p,0)+1;n//=p
 if n>1:
  if P(n):d[n]=d.get(n,0)+1
  else:g=R(n);F(g,d);F(n//g,d)
def S(n):
 if n in C:return C[n]
 d={};F(n,d)
 C[n]=a=prod((p**(e+1)-1)//(p-1)for p,e in d.items())
 return a
def V(t):
 a=[*map(int,t.split())]
 return''.join(f'{S(x)}\n'for x in a[1:1+a[0]])if a else''
E=os.environ.get
I=E('MAKEFUN_INPUT_DIR','/input');O=E('MAKEFUN_OUTPUT_DIR','/output')
try:L=sorted(f for f in os.listdir(I)if f.endswith('.in'))
except:L=[]
if L:
 os.makedirs(O,exist_ok=True)
 for f in L:open(O+'/'+f[:-3]+'.out','w').write(V(open(I+'/'+f).read()))
else:sys.stdout.write(V(sys.stdin.read()))
