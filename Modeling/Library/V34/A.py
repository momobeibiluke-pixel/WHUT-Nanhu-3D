import csv,itertools
# Single fixed light between the 4 and 5 metre jambs.
zone=block(4,-27.9,5.89,5,-26.45,11.4)
boundary=block(3.99998,-27.92,5.85,5.00002,-26.44,11.401)
src={i:mesh(i) for i in (27,63,64,71,73)}
slab,glass,frame,channel,mat=src.values()
beam=mesh(252).translate(tuple(O[252].location))
# Stop lining below slab. Cut a folded edge to catch light under the header.
channel=channel-(slab^boundary)
fold=block(4,-26.774,9.904,4.82,-26.52,9.92)+block(4,-26.774,9.92,4.82,-26.752,9.952)
channel+=fold-beam
# bedding under threshold and mat, retain the drainage tracks
channel+=block(-5.99,-27.125,6,5.99,-26.922,6.024)
mat+=(mat^block(-7,-28,6.01,7,-25,6.022)).translate((0,0,-.01))-mesh(64)-mesh(69)-mesh(63)
# Split fixed glass at transoms. Thin face rebates are inside the stationary light.
trim=[]
for x in [4.023,4.968]:
 trim.append(block(x,-26.875,6.064,x+.009,-26.798,10.535))
for z in [6.064,6.877,6.934,8.967,9.024,9.939,9.992]:
 trim.append(block(4.023,-26.873,z,4.977,-26.798,z+.009))
trim.append(block(4,-26.916,6.036,5,-26.77,6.077))
frame=(frame+union(trim))-((slab+channel+beam)^boundary)
glass=glass-((frame+channel+beam)^boundary)
mat=mat-((frame+glass+channel)^boundary)
after={27:slab,63:glass,64:frame,71:channel,73:mat}
with (R/'contact.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['a','b','before_cm3','after_cm3'])
 for i,j in itertools.combinations(src,2):
  a,b=[abs(((m[i]^m[j])^zone).volume())*1e6 for m in [src,after]]
  w.writerow([i,j,round(a,3),round(b,3)]);assert b<.02,(i,j,b)
for i in (63,64,71,73):replace(i,after[i])
# Continue stone finish to existing landing perimeter. Joint grid matches #13 world UV.
skin=block(-10.7,-32.665000915527344,5.976,10.7,-26.92,6)
grooves=[block(x-.002,-32.67,5.996,x+.002,-26.91,6.02) for x in np.arange(-8,9)*1.2]
for y in np.arange(-38,-32)*.84:grooves.append(block(-10.71,y-.002,5.996,10.71,y+.002,6.02))
replace(27,slab-skin)
replace(13,mesh(13)+(skin-union(grooves)),.001)
assert (mesh(27)^mesh(13)).volume()<1e-6
assert bounds(103)==old[103]
# East stair assembly. Use the existing #68 shoes as the common seating plane.
limit=block(8.95,-52,-.5,9.5,-36.2,12)
shoe=mesh(68)^limit
st=mesh(13)
a,b=mesh(16),mesh(23)
feet=[]
for o in shoe.decompose():
 x,y,z,X,Y,Z=o.bounding_box()
 feet.append(block(x-.01,y-.01,z-.5,X+.01,Y+.01,Z))
cut=union(feet)
replace(16,a-cut,.0015)
replace(23,(b-cut)-(mesh(16)^limit),.001)
replace(13,st-shoe,.001)
# Return rail: 4 cantilevered feet. Side-fixed channel bears on stair flank,
# terminates on existing terrace without extending the walking surface.
posts=[q for q in B[64] if 10.78<q[0]<10.79 and -36.71<q[1]<-35.8 and q[2]==6.]
under=mesh(26)
seat=block(10.7,-36.719,5.916,10.856,-36.185,6)-under
plate=block(10.7,-36.719,5.79,10.718,-36.185,5.916)-under
foot=[]
for x,y,z,X,Y,Z in posts:
 if y< -36.22:
  foot.append(block(x-.016,y-.016,6,X+.016,Y+.016,6.022))
rail=mesh(64)+seat+plate+union(foot)
replace(64,rail)
with (R/'stair.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['pair','before_cm3','after_cm3'])
 for i,j,m,n in [(13,68,st,shoe),(16,68,a,shoe),(23,68,b,shoe),(16,13,a,st),(23,13,b,st),(16,23,a,b)]:
  u=((m^n)^limit).volume();v=((mesh(i)^mesh(j))^limit).volume()
  w.writerow([str(i)+'/'+str(j),round(1e6*u,3),round(1e6*v,3)]);assert abs(v)<1e-7
 w.writerow(['unsupported rail feet',len(foot),0])
assert len(foot)==4
