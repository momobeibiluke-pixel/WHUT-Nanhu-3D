"""Retain the V35-A reading platforms and aisles. Rebuild furniture connections.
017 supports independent light tables, dark slender legs, freestanding tubular lights
and timber casework. Seating footprints are retained. Small joints / stock are inferred.
"""
import random
rng=random.Random(35012)
def chunks(i):
 return [tuple(round(v,5)for v in q.bounding_box())for q in W(i).decompose()]
def roundtop(w,d,z,Z,r=.025):
 # Clipped and eased corners. No coplanar skin over the top.
 return hull([(i*x,j*y,t)for t in [z,Z] for i in (-1,1)for j in (-1,1)
              for x,y in [(w*.5-r,d*.5),(w*.5-r*.293,d*.5-r*.293),(w*.5,d*.5-r)]])
def off(m,x,y,z,side=1):
 return (m if side>0 else m.rotate((0,0,180))).translate((x,y,z))
def join(seq):
 items=list(seq)
 return union(items) if len(items)>1 else items[0]
records=[['group','index','X','Z','level_Y','facing_Z','width','depth']]
def record(key,x,y,z,side,w,d):
 records.append([key,len(records),round(x,4),round(y,4),round(z,4),-side,w,d])
def profile(y,z,w,d,taper):
 return [(x+u,d0+y,z+dz) for dz,x,A in [(0,0,w*.5),(.376,-taper,w*.40)]
         for u in (-A,A)for d0 in (-d*.5,d*.5)]
@functools.lru_cache(None)
def chair(style):
 # Coordinates are local to the seat centre; +Y is the back.
 w,d,h,backH=[(.46,.42,.46,.894),(.458,.423,.48,.865),(.49,.44,.47,.87)][style]
 front=-d*.5+.051;rear=d*.5-.049
 underside=h-.056
 pad=roundtop(w,d,underside,h,.039)
 z1=h+.106;z2=backH
 y=d*.5+.015
 # Three sections give the back a concave inner face and a slight rake.
 def yz(u,L):
  return (y-.029*(u/(w*.5))**2+.034*(L-z1)/(z2-z1),L)
 pieces=[]
 xs=[w*u for u in [-.49,-.25,0,.25,.49]]
 for k in range(4):
  def point(x,f,b):
   trim=max(0,abs(x)-.435*w)*.63
   a,H=yz(x,z2-trim if f else z1+trim)
   return (x,a+b,H)
  pieces.append(hull([point(x,f,b)for x in xs[k:k+2]for f in [0,1]for b in [-.016,.016]]))
 back=union(pieces)
 legs=[];a=w*.5-.043
 for s in (-1,1):
  xc=s*a
  for end in [front,rear]:
   legs.append(hull([(xc+s*tx+u,end+ty+v,zz)
     for tx,ty,b,zz in [(.018,(-.024 if end<0 else .033),.0125,0),(0,0,.016,underside)]
     for u in (-b,b)for v in (-b,b)]))
  legs.append(block(xc-.016,front-.016,underside-.033,xc+.016,rear+.024,underside))
  # A continuous return from the rear legs to the back. The seat and back are rebated.
  legs.append(hull([(xc+u,yy+v,zz)for yy,zz in [(rear,underside-.033),(d*.5+.005,h+.03),(d*.5+.027,z2-.047)]
                    for u in [-.014,.014]for v in [-.014,.014]]))
 legs.append(block(-a,-.014,underside-.036,a,.014,underside))
 metal=union(legs)
 return metal,pad-metal,back-metal
def chairparts(q,index,side):
 x,y,z,X,Y,Z=q;xc=(x+X)/2;yc=(y+Y)/2;h=round(Z-[.46,.48,.47][index],3)
 record(['atrium-seat','bay-seat','study-seat'][index],xc,yc,h,side,X-x,Y-y)
 return [off(m,xc,yc,h,side)for m in chair(index)]
def chairFacing(q,backs):
 x,y,z,X,Y,Z=q;cx=(x+X)/2;cy=(y+Y)/2
 candidates=[(b+B)/2-cy for a,b,c,A,B,C in backs if abs((a+A)/2-cx)<.01 and abs((b+B)/2-cy)<.32 and c<=Z+.02 and C>Z+.2]
 assert len(candidates)==1,(q,candidates)
 return np.sign(candidates[0])
@functools.lru_cache(None)
def desk(w,d,h,raised=False):
 # Slim square section posts, ring stretcher and a recessed cable lid with back slot.
 top=roundtop(w,d,h-.048,h,.018)
 common=block(-.191,-.057,h-.027,.191,.057,h+.01)
 top=top-common
 lid=block(-.19,-.056,h-.027,.19,.056,h-.002)-block(-.133,.024,h-.013,.133,.057,h+.01)
 structure=[];a=w/2-.073;b=d/2-.066
 for s in [-1,1]:
  for j in [-1,1]:
   structure.append(block(s*a-.019,j*b-.019,0,s*a+.019,j*b+.019,h-.048))
  structure.append(block(s*a-.017,-b,h-.091,s*a+.017,b,h-.048))
  structure.append(block(-a,s*b-.017,h-.091,a,s*b+.017,h-.048))
 if raised:
  structure.append(block(-a,-.026,h-.125,a,.026,h-.048))
 return top,lid,union(structure)

# 017, stepped atrium study areas. All old guard uprights, platform cuts, wall lighting survive.
prev49=chunks(49)
oak=[many(49,lambda q:abs(q[3]-q[0]-10.6)>.01)]
brass=[many(51,lambda q:q[3]-q[0]>1)]
frame=[many(52,lambda q:q[5]-q[2]>.5)]
timber=[];light=[many(55,lambda q:q[3]-q[0]<2)]
seat=[];ivory=[]
lowBack=chunks(57)
for q in chunks(56):
 a,b,c=chairparts(q,0,chairFacing(q,lowBack))
 frame.append(a);seat.append(b);ivory.append(c)
# A reading point between desks leaves the tabletop and the passage clear.
stem=union([bore(0,0,0,.022,.076,12),bore(0,0,.022,1.08,.040,12),bore(0,0,1.08,1.099,.043,12)])
diff=bore(0,0,1.099,1.58,.038,12)
cap=bore(0,0,1.58,1.603,.041,12)
for x,y,z,X,Y,Z in prev49:
 if abs(X-x-10.6)>.01:continue
 yc=(y+Y)*.5;xc=(x+X)*.5;h=round(Z-.79,3)
 for n in range(-3,4):
  px=xc+n*1.45
  a,b,c=desk(1.27,1.028,.79)
  ivory.append(off(a,px,yc,h));timber.append(off(b,px,yc,h));frame.append(off(c,px,yc,h))
  record('atrium-desk',px,yc,h,0,1.27,1.028)
 for n in (-2.5,-.5,1.5,3.5):
  px=xc+n*1.45
  frame.append(off(stem,px,yc,h));brass.append(off(cap,px,yc,h));light.append(off(diff,px,yc,h))
  record('reading-light',px,yc,h,0,.152,.152)
assert len(seat)==168 and len(timber)==84
for i,t in [(49,oak),(51,brass),(52,frame),(54,timber),(55,light),(56,seat),(57,ivory)]:put(i,join(t))

# Study area. Preserve the side-room lighting grids, all footprints and all aisle clearances.
oldOak=chunks(58);backs=[p for p in oldOak if p[4]-p[1]<.1]
frames=[many(61,lambda q:q[3]-q[0]>4.5)]
wood=[];cushion=[];shade=[]
for q in chunks(62):
 a,b,c=chairparts(q,1 if q[3]-q[0]<.48 else 2,chairFacing(q,backs))
 frames.append(a);cushion.append(b);wood.append(c)
for x,y,z,X,Y,Z in oldOak:
 if .9<Y-y<1.5:
  xc=(x+X)*.5;yc=(y+Y)*.5
  large=X-x>2;h=.81 if large else .76;level=round(Z-h,3)
  a,b,c=desk(round(X-x,3),round(Y-y,3),h,large)
  wood.append(off(a,xc,yc,level));frames.extend([off(b,xc,yc,level),off(c,xc,yc,level)])
  record('study-desk' if large else 'bay-desk',xc,yc,level,0,X-x,Y-y)

# 36 double-sided units. Recessed dark plinth + centre board, five real bays and 4 decks.
# Bindings reuse existing library finishes. No raster book strip and no blank cover planes.
U=[];S=[]
for j in range(6):
 v=-2.38+j*.952
 U.append(block(-.22,v-.020,.079,.22,v+.020,1.75))
U.extend([block(-.22,-2.4,1.714,.22,2.4,1.75),block(-.22,-2.4,.079,.22,2.4,.112)])
for j in range(1,4):
 h=.112+.404*j
 U.append(block(-.211,-2.38,h-.029,.211,2.38,h))
unit=union(U)
core=union([block(-.179,-2.35,0,.179,2.35,.079),block(-.009,-2.36,.112,.009,2.36,1.714)])-unit
stocked=[[]for j in range(5)]
for x,y,z,X,Y,Z in oldOak:
 if Y-y<4:continue
 u=(x+X)*.5;v=(y+Y)*.5
 wood.append(off(unit,u,v,z));shade.append(off(core,u,v,z));record('bookcase',u,v,z,0,.44,4.80)
 for j in range(5):
  for k in range(4):
   for side in (-1,1):
    if rng.random()<(.21 if z<7 else .38):continue
    edge=rng.choice([-1,1]);start=v-2.38+.952*(j+(1 if edge==-1 else 0))+.026*edge
    level=z+.112+.404*k
    tone=rng.randrange(5);mx=rng.uniform(.264,.346)
    for _ in range(rng.randint(4,13)):
     w=rng.uniform(.031,.063);sz=mx*rng.uniform(.83,1);depth=rng.uniform(.14,.182)
     if rng.random()<.42:tone=rng.randrange(5)
     stocked[tone].append(extent(u+.013*side,start,level,u+(.013+depth)*side,start+edge*w,level+sz))
     start+=edge*(w+.002)
assert len(cushion)==252 and len(shade)==36
for i,t in [(58,wood),(59,shade),(61,frames),(62,cushion)]:put(i,join(t))
for j,template in enumerate([54,57,61,62,58]):
 piece(440+j,'Shelf contents|Binding '+str(j+1),template,join(stocked[j]))
write_note('reading.csv',records)
write_note('bindings.csv',[['mesh','material_source','count'],*[[440+i,t,len(stocked[i])]for i,t in enumerate([54,57,61,62,58])]])
print('CASEWORK',len(shade),[len(g)for g in stocked],collections.Counter(q[0]for q in records[1:]))

