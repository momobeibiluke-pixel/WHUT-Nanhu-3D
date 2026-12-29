import csv
# East return. Retain the rail and the cast-in stair edge.
u=mesh(64)-block(10.699,-36.73,5.77,10.86,-36.18,6.0)
u-=block(10.76,-36.73,5.999,10.85,-36.221,6.02201)
under=mesh(26)
pads=[]
for q in B[64]:
 x,y,z,X,Y,Z=q
 if 10.78<x<10.79 and -36.71<y< -36.22 and z==6:
  c=(y+Y)/2
  # Round ferrule with a folded tapered web on each side of the post axis.
  pads.append(M.cylinder(.034,.034,.027,24).translate((10.8,c,5.988)))
  pads.append(block(10.7,c-.037,5.893,10.709,c+.037,5.99))
  pads.append(block(10.7,c-.036,5.98,10.831,c+.036,5.99))
  for a in [0.]:
   pads.append(M.hull_points(np.array([(x,c+a+b,h) for x,h in [(10.708,5.906),(10.708,5.981),(10.82,5.981)] for b in [-.005,.005]])))
assert len(pads)==16
replace(64,u+(union(pads)-under))
# Photo 05. Preserve lettering and shoe elevations. Recessed support under stone top.
cap=block(-4.6,-41.04,5.39,4.6,-39.03,5.99)
cap-=block(-4.61,-40.994,5.38,4.61,-40.981,5.403)
base=block(-4.14,-40.605,4.2,4.14,-39.14,5.355)
base+=block(-4.095,-40.565,5.355,4.095,-39.17,5.39)
stairs=mesh(13)
before=mesh(22)
feet=before-block(-5,-42,3,5,-38,5.25)
replace(21,cap,.009)
replace(22,(base-stairs)+feet,.003)
assert (mesh(22)^stairs).volume()<.00001
with (R/'beams.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['index','part','center X','pitch','width X','depth Y','height Z'])
 for group in (range(201,218),range(221,234),range(241,245),range(251,253),range(261,277),range(281,298)):
  last=None
  for i in group:
   x,y,z,X,Y,Z=bounds(i);c=(x+X)/2
   w.writerow([i,O[i].name,round(c,4),round(c-last,4) if last!=None else '',round(X-x,4),round(Y-y,4),round(Z-z,4)])
   last=c
print('support before and after overlap', (before^stairs).volume(),(mesh(22)^stairs).volume())

assert (mesh(64)^block(10.74,-36.63,5.8,10.846,-36.61,6.04)).is_empty()
assert abs((mesh(64)^block(10.701,-36.72,5.75,10.86,-36.22,6.03)^mesh(26)).volume())<1e-7
assert (mesh(21)^stairs).volume()<1e-6
assert (mesh(21)^mesh(22)).volume()<1e-6
