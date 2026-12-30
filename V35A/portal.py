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
 cuts.append(sidebox(s,12.88,13.773,-36.4,-35.02,16.14,25.44))
 # Select the solid leading edge of the original recessed floor band only.
 seats.append(hull([(s*x,y,z) for x,yf in [(12.922,-35.02),(22.395,-36.215)]
                    for y in (yf,-32.475) for z in (20.82,22.32)]))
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

