"""Reviewable infill at the fall edges shown by 043 / 008. Existing palette only."""
# The plan is confirmed; the fine-guard detail is provisional, kept behind the front plane.
ng=[];nf=[]
def guard_line(a,b,h,step):
 x,y=a;X,Y=b
 length=math.hypot(X-x,Y-y);n=round(length/step)
 def p(t):return (x+t*(X-x),y+t*(Y-y),h)
 nf.append(oriented(p(0),p(1),.028,1.064,1.116,.028))
 for k in range(n+1):
  u,v,z=p(k/n)
  nf.append(block(u-.019,v-.019,z,u+.019,v+.019,z+1.064))
  nf.append(block(u-.042,v-.042,z,u+.042,v+.042,z+.03))
  if k<n:ng.append(oriented(p(k/n+.019/length),p((k+1)/n-.019/length),.007,.072,1.064))
guard_line((-22.34,45.055),(22.34,45.055),6.1,1.49)
for s in (-1,1):
 guard_line((22.34*s,45.055),(22.34*s,36.095),6.1,1.40)
 guard_line((22.60*s,36.095),(31.36*s,36.095),6,1.46)
 # Bridge only the step in datum. Preserve the walkable route onto the central platform.
 nf.append(extent(22.34*s,36.067,7.164,22.60*s,36.123,7.216))
 nf.append(block(22.60*s-.019,36.076,7.11,22.60*s+.019,36.114,7.18))
 ng.append(extent(22.359*s,36.088,6.18,22.581*s,36.102,7.164))
 # No cross-bar across the continuing gallery at |x| = 31.5.
# Bear every foot on the actual upper surface. The lower lip is 900 mm below.
for s in [-1,1]:
 for x,y,h,target in [(s*u,45.055,6.1,77) for u in np.linspace(0,22.34,16)]+[(s*22.34,v,6.1,77) for v in np.linspace(36.095,45.055,8)]+[(s*u,36.095,6,26) for u in np.linspace(22.6,31.36,7)]:
  hit=W(target).ray_cast((x,y,h+.05),(x,y,h-.05))
  assert hit and abs(hit[0].position[2]-h)<.0001,(x,y,h)
guards=union(nf)
put(75,W(75)+guards)
put(74,W(74)+(union(ng)-guards))
# Remove the 10 mm shadow slit beneath the two 44 m roof-terrace shoe channels.
obj=O[90];count=0
for v in obj.data.vertices:
 x,y,z=v.co
 if abs(abs(y)-17.98)<.06 and abs(z-54.84)<.0001:
  v.co.z=54.83;count+=1
assert count>=8
obj.data.update();changed.add(90)

