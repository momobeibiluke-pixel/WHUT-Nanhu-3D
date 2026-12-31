# Registered to the existing side spans. Intervals estimated from project photos 66/72.
def revise(i,v):
 if i not in (5,10):return v
 out=[]
 def box(x,r,y,s,z,t):
  a,b,c,d=(x,y,z),(r,y,z),(r,s,z),(x,s,z)
  e,f,g,h=(x,y,t),(r,y,t),(r,s,t),(x,s,t)
  for l,m,n,p in [(a,e,f,b),(b,f,g,c),(c,g,h,d),(d,h,e,a),(e,h,g,f),(a,b,c,d)]:out.extend((l,m,n,l,n,p))
 for j in range(0,len(v),36):
  block=v[j:j+36]
  (x,r),(y,s),(z,t)=[(min(u),max(u)) for u in zip(*block)]
  level=round(((z+t)/2-13.8)/4.8)
  if z>20.99 and (y>12 if i==5 else s<-12):continue
  if t-z>3 and s<-32.45 and level in ([5] if i==5 else [3,8]):continue
  out.extend(block)
 # One photo-aligned flank. Opposite flank mirrored as in the baseline.
 sign=1 if i==5 else -1
 def panel(a,b,z,t,fin=False):
  if b<=a:return
  x,r=sorted([sign*38.38,sign*(42.4 if fin else 42.38)])
  y,s=sorted([sign*a,sign*b])
  box(x,r,y,s,z,t)
 lo,hi=12.3,36.215
 pitch=(hi-lo)/13
 def pos(k):return lo+k*pitch
 links={9:(3,10),8:(0,3),7:(5,8),6:(6,8),5:(0,5),3:(6,10)}
 for j in range(2,10):
  z=11.4+j*4.8
  for l,a,b in [(j,z,z+.87),(j+1,z+4.18,z+4.8)]:
   if l in links:
    u,w=links[l];panel(lo,pos(u),a,b);panel(pos(w),hi,a,b)
   else:panel(lo,hi,a,b)
  for k in range(14):
   if (j==7 and k>=9) or (j==3 and 0<k<5):continue
   def join(l):return l in links and links[l][0]<=k<=links[l][1]
   panel(max(lo,pos(k)-.39),min(hi,pos(k)+.39),z if join(j) else z+.86,z+4.8 if join(j+1) else z+4.2,True)
 # End returns at the inner line of the perpendicular facade.
 result=[]
 for j in range(0,len(out),36):
  block=out[j:j+36]
  u=[p[1] for p in block]
  if min(u)>=32.5 or max(u)<=-32.5:continue
  result.extend((x,max(-32.5,min(32.5,y)),z) for x,y,z in block)
 return result

