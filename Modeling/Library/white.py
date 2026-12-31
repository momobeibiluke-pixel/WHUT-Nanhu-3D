"""Central returns only. 003 + 026 control the rhythm, 010 + 029 control which surface is forward."""
# The inside jamb / bearing is retained behind the screen.
wall=W(102)
F=cast(-36.215);Bck=cast(-32.475)
reliefs=[];bands=[];removed=[];lights100=[];bars101=[];innerCuts=[]
for s in (-1,1):
 def seg(x,X,z,Z,start=F,stop=Bck):
  return extent(s*x,start,z,s*X,stop,Z)
 # Clip within a window bay, to leave the next rib intact.
 wall-=seg(12.195,23.066,cast(11.4),cast(25.44),-36.82,Bck)
 inner=cast(12.922);end=23.066;foldEnd=22.395
 low=cast(11.4);high=cast(25.44)
 # Straight, full-depth lower register, with no angled notch or blind extra strip.
 bands.extend([seg(inner,end,low,12.99),seg(inner,end,16.14,16.89)])
 # Actual folded face. The thickness measured vertically stays constant through the bend.
 def front(x):
  return F+2.23*max(0,min(1,(foldEnd-x)/(foldEnd-inner)))
 def fold(x,X,z,Z):
  return hull([(s*u,v,h)for u in [x,X]for v in [front(u),Bck]for h in [z,Z]])
 bands.append(fold(inner,foldEnd,20.82,22.32))
 bands.append(seg(foldEnd,end,20.82,22.32))
 # Only the middle screen is set back. Its first and last piers line up with the returns.
 ribs=[(inner,13.772)]+[(k*1.493-.335,k*1.493+.335)for k in range(10,16)]
 for j,(a,b) in enumerate(ribs):
  bands.append(seg(a,b,12.99,16.14))
  bands.append(seg(a,b,16.89,20.82,-33.925))
  if a<foldEnd:bands.append(fold(a,min(b,foldEnd),22.32,high))
  if b>foldEnd:bands.append(seg(max(a,foldEnd),b,22.32,high))
  reliefs.append(['E' if s==1 else 'W',j+1,round(s*(a+b)/2,4),round(b-a,4),-36.215,-33.925,round(front((a+b)/2),4)])
 # 033/034/035 show glazing directly behind shallow fins, not a three metre tunnel.
 # Set a single glazing line per bay; step the top glazing with the sloping return.
 for n,(z,Z,datum,crossY) in enumerate([(12.99,16.14,lambda x:F,13.795),(16.89,20.82,lambda x:-33.925,18.60),(22.32,25.44,front,23.40)]):
  ed=cast(22.06);st=cast(13.772)
  removed.append(seg(st,ed,z,Z,-32.551,-32.31))
  def strip(x,X,l,h,d,D):
   return hull([(s*u,datum(u)+dep,r) for u in (x,X) for dep in (d,D) for r in (l,h)])
  # A single plane through the back of all six slots avoids residual internal mullion stubs.
  innerCuts.append(hull([(s*u,y,v)for u in (st,ed) for y in (datum(u)+.708,-32.40)for v in (z,Z)]))
  lights100.append(strip(st,ed,z,Z,.708,.746))
  for j,((p,a),(b,q)) in enumerate(zip(ribs,ribs[1:])):
   bars101.append(strip(a,b,crossY-.023,crossY+.023,.662,.762))
   for x,X in [(a,a+.021),(b-.021,b)]:
    bars101.append(strip(x,X,z,Z,.662,.762))
   for l,h in [(z,z+.023),(Z-.023,Z)]:
    bars101.append(strip(a,b,l,h,.662,.762))
 # Small transverse return under the inboard corner beam. No change to beam spacing.
 bands.append(seg(cast(12.252),inner,cast(15.844),cast(20.18),cast(-33.545)))
wall=(wall+union(bands))-union(innerCuts)
# Keep original glazing and slab cuts behind the piers, including the existing bearing pockets.
wall-=W(64)+W(63)
put(102,wall)
clearance=union(removed)
aprons=W(101)-clearance-wall
newFrames=union(bars101)-wall
put(101,aprons+newFrames)
put(100,((W(100)-clearance)+union(lights100))-wall-W(101))
write_note('white.csv',[['side','pier','x','width','lower_Z','middle_Z','upper_Z'],*reliefs])
# Southern piers in 042 have 4 groups per side including the end return.
# The backing and central reveal are visible at the end of the terrace in 010 / 026.
posts=[];tab=[]
existing=many(65,lambda a:a[1]>-35.075)
for s in (-1,1):
 for k,x in enumerate([14.045,22.5,31.5,39.735]):
  def pier(a,b,d):return extent(s*(x+a),d,6,s*(x+b),cast(-32.76),cast(11.4))
  item=pier(-1.11,-.245,-35.747)+pier(.245,1.11,-35.747)+pier(-.245,.245,-35.102)
  posts.append(item)
  tab.append([s,k+1,s*x,2.22,-35.747,-35.102,6,11.4])
pall=(existing+union(posts))-W(64)-W(63)-W(102)-W(26)-W(27)
put(65,pall,.003)
write_note('side-piers.csv',[['side','station','x','width','front_Z','core_Z','foot','head'],*tab])

