from collections import defaultdict
D=defaultdict(list)
def box(i,x,r,y,s,z,t):
 assert x<r and y<s and z<t
 a,b,c,d=(x,y,z),(r,y,z),(r,s,z),(x,s,z)
 e,f,g,h=(x,y,t),(r,y,t),(r,s,t),(x,s,t)
 for l,m,n,p in [(a,e,f,b),(b,f,g,c),(c,g,h,d),(d,h,e,a),(e,h,g,f),(a,b,c,d)]:D[i].extend((l,m,n,l,n,p))
for sign in (-1,1):
 for x in [4.5,5.96,11.8,22.9,34.6]:
  x*=sign
  box(65,x-.35,x+.35,-35.2,-32.81,6,17 if abs(x)<7 else 11.4)
 for j in range(5):
  y=-51.81+3*j;h=1.38+j*1.2
  a,b=sorted((sign*(10.5+.15*j),sign*(15+j*1.55)))
  box(14,a,b,y,y+3.05,0,h)
  box(14,a-.04,b+.04,y-.05,y+3.05,h,h+.095)
  for n in range(12):
   x=a+.28+(b-a-.56)*n/11
   box(15,x-.21,x+.21,y+.23,y+1.1,h+.095,h+.26+.035*(n%3))
for n,z,y in [(17,21.6,-36.35),(16,15.95,-35.95)]:
 for j in range(n):
  x=(j-(n-1)/2)*1.46
  box(65,x-.34,x+.34,y,-32.72,z,25.8 if n==17 else 21.59)
  box(112,x-.32,x+.32,y+.12,-32.76,z-.65,z)
  box(113,x-.29,x+.29,y+.63,-32.8,z-1.24,z-.65)
  box(67,x-.35,x+.35,y-.09,y,z,z+.7)
  for a in [-.28,-.14,.04,.25]:
   box(114,x+a,x+a+.034,y-.115,y-.09,z+.08,z+.63)
  for h in [.08,.33,.61]:
   box(114,x-.28,x+.28,y-.115,y-.09,z+h,z+h+.03)
# photo 72: broad square maze modules with a smaller interlocking path
for side in [1,-1]:
 for j in range(7):
  for k in range(6):
   def line(a,b,c,d):
    u= -12.3+4.1*k;h=21+4.8*j
    x,r=sorted([42.54*side,42.66*side])
    box((105 if side==1 else 109)+(j+k)%3,x,r,u+min(a,c)*4.1-.063,u+max(a,c)*4.1+.063,h+min(b,d)*4.8-.063,h+max(b,d)*4.8+.063)
   # photo 72: broken orthogonal strokes with varying central stems
   motifs=[
    ['1519','5191','5559','1595','3393','3777','3139','7179'],
    ['1191','1595','1999','5159','3337','7377','3797'],
    ['1119','1191','1999','9199','3373','7377','3777','5559'],
    ['1191','3139','7179','3373','3777','1517','9597','1595'],
    ['1131','3135','1555','5159','7191','7177','5797','1999'],
    ['1119','5171','5157','3373','7379','1595','3539','7999']]
   for seg in motifs[(k*5+j*3+j*k)%6]+['0501','9095','5550','5999']:
    a,b,c,d=[int(t)/10 for t in seg]
    if k%2:a,c=1-a,1-c
    if j%2:b,d=1-b,1-d
    line(a,b,c,d)
