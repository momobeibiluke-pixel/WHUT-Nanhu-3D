"""003 frontal / 010 calibrated eye / 029 oblique. Retain the stagger and the deep outer reveal."""
def sidebox(side,x,X,y,Y,z,Z):
 return extent(side*x,y,z,side*X,Y,Z)
# Change the ends, not the 1.485 pitch, stave count, central passage or sign.
shell=W(102);seats=[];cuts=[]
for s,upper,ret,mid in [(-1,201,281,221),(1,217,297,233)]:
 # Remove the two blind stubs and the step on the bottom of the outer pendant.
 put(ret,sidebox(s,11.508,12.252,-35.18,-33.086,19.26,20.18),.0016)
 put(mid,sidebox(s,11.508,12.252,-33.83,-33.086,14.25,19.26),.002)
 # First pier steps back where it meets the head. The adjacent bands continue,
 # with a taper through the first six bays visible in 003. Front reveal stays open.
 cuts.append(sidebox(s,12.90,13.78,-36.4,-35.02,16.14,25.44))
 # Continuous folded sill, taken from the change in height in 003 and
 # the near reveal in 010. Return the intermediate ribs onto the band.
 def face(x):return -35.02-1.195*min(1,max(0,(x-13.772)/8.623))
 seats.append(hull([(s*x,y,z) for x in (13.772,22.395) for y in (face(x),-32.475)
                    for z in (20.14+.68*(x-13.772)/8.623,22.32)]))
 for k in range(10,16):
  c=k*1.493
  a,b=c-.335,c+.335
  if k>=11:seats.append(hull([(s*x,y,z) for x in (a,b) for y in (face(x),-32.475) for z in (22.32,25.44)]))
  # Preserve light between successive ribs, with the second row set deeper.
  if k>=11:seats.append(hull([(s*x,y,z) for x in (a,b) for y in (-34.89+.13*(x-14.595),-32.475)
                    for z in (16.86,20.82)]))
 cuts.append(sidebox(s,12.9,13.774,-35.04,-33.41,16.86,20.14))
 # A sloping cheek closes the previous abrupt end of the lower sill.
 cuts.append(hull([(s*x,y,z) for x in (12.922,14.595)
                   for y in (-36.40,-35.02-1.195*(x-12.922)/1.673) for z in (11.40,16.14)]))
 cuts.append(hull([(s*x,y,z) for x in (13.77,14.595)
                   for y in (-36.40,-35.02-1.195*(x-13.77)/.825) for z in (16.14,16.86)]))
 # Back of the cheek bears on the two outer stems behind the decorated face,
 # as in 010. The visible pendant still projects below the return.
 seats.append(sidebox(s,12.252,12.94,-33.545,-32.475,15.844,20.18))
shell=(shell-union(cuts))+union(seats)
put(102,shell)
# Re-seat the original bottom medallions on the two straightened end faces;
# translate every relief vertex, keep all stamped detail, topology, and slot IDs.
for i in (67,113,114):
 o=O[i];n=0
 for v in o.data.vertices:
  x,y,z=o.matrix_world@v.co
  if abs(x)>11.48 and 19.16<z<19.30 and y< -34.40:
   v.co.y+=.20;n+=1
 assert n>0,(i,n)
 o.data.update();changed.add(i)
# All four full-height posts are in one plane and now meet their paired beams.
for i in range(241,245):
 o=O[i]
 for v in o.data.vertices:
  for j in [0,1]:
   v.co[j]*=.744/.741
 o.data.update();changed.add(i)
lower=[]
for i in range(261,277):
 a,b,c,d,e,f=[round(float(v),4) for v in old[i]]
 m=block(a,b,c,d,-27.07,f)
 lower.append(m)
# Real rear binders, seat their ends in the side reveals. Equal half-laps across
# the lower tier replace overlapping solids. No load-bearing joint against a pane.
bind=[]
for h in (15.14,20.22):
 bind.append(block(-12.922,-27.65,h,12.922,-27.07,h+.66))
upper=W(112)^block(-13,-37,20,13,-27.07,21.1)
rear=union(bind)
for i,m in enumerate(lower,261):
 a,b,c,d,e,f=m.bounding_box()
 notch=block(a,-27.65,15.47,d,-27.07,15.844)
 put(i,m-notch,.002)
 rear=rear-(m-notch)
put(112,upper+rear,.002)
# Lower lobby beams continue through the transom and enter shallow pockets
# below the walking finish. Keep their full height, retain 116 mm above the seat.
beams=W(251)+W(252)
sl=W(27)-beams-shell
put(27,sl)
put(28,W(28)-shell)
# Slender return jambs complete the wall -> frame -> glass chain under the head.
stiles=[]
for s in [-1,1]:
 stiles.append(sidebox(s,12.888,12.977,-26.91,-26.80,6,25.44))
 stiles.append(sidebox(s,12.902,12.997,-32.76,-26.80,11.35,11.4))
# Cap openings at the bearer, not at the glass. Retain a ventilated gap behind it.
fr=(W(64)+union(stiles))-beams-sl-shell-W(43)-W(65)
put(64,fr)
put(63,W(63)-fr-W(43)-shell)
put(71,W(71)-beams-sl-fr-W(72))

