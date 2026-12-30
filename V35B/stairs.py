"""Retain toe, top, width and 36 risers. Recover the landing and six pairs of light standards."""
# Reproduce the shallow reveal on the original riser below each inset nosing.
start=-51.915;end=-37.215;run=.327
travel=[start+j*run for j in range(18)]+[end-(17-j)*run for j in range(18)]
z0=-.605
stairs=W(13)-block(-12,-54,-1,12,-36.80,8)
runs=[];nosings=[];recesses=[]
for j,y in enumerate(travel):
 h=round((j+1)/6,6)
 stop=travel[j+1] if j<35 else -36.798
 runs.append(block(-10.7,y,z0,10.7,stop,h))
 # A narrow stone nosing, seated in a rebate. No surface layer over the whole stair.
 nosings.append(block(-10.697,y-.013,h-.033,10.697,y+.047,h+.0025))
 recesses.append(block(-10.695,y-.017,h-.055,10.695,y+.008,h-.046))
# Reuse the old slab under the terrace. There is an existing rebate at the hall floor.
terr=W(14)+W(26)
stairs=(stairs+union(runs))-union(recesses)-terr
caps=union(nosings)-terr
# Supports and glazing of the luminaires. All six bases on actual treads.
legs=[];pieces=[];liners=[];glow=[];mounts=[]
records=[]
for s in (-1,1):
 for j,k in enumerate([0,9,17,18,26,35]):
  x=s*9.20;y=travel[k]+.18;h=round((k+1)/6,6);H=h+6.30
  records.append([s,j+1,k+1,x,round(y,4),h,H])
  def l(a,b,c,d,e,f):return block(x+a,y+b,c,x+d,y+e,f)
  mounts.append(l(-.184,-.124,h-.024,.184,.124,h+.040))
  mounts.append(l(-.16,-.114,h+.04,.16,.114,h+.077))
  # Recessed translucent insert on a dark casing with a narrow lip.
  p=h+2.605;q=h+5.251
  for t in [-1,1]:
   a,b=sorted([.050*t,.162*t])
   legs.append(l(a,-.108,h+.077,b,.108,H))
  pieces.extend([l(-.05,-.108,h+.077,.05,.108,p),l(-.05,-.108,q,.05,.108,H)])
  liners.append(l(-.05,-.082,p,.05,.089,q))
  glow.append(l(-.05,-.1,p+.035,.05,-.082,q-.035))
assert len(records)==12
fixings=union(mounts)
put(13,stairs-fixings-caps,.001)
put(25,caps,.0018)
put(16,union(legs),.0025)
put(23,union(pieces),.0018)
put(17,union(liners),.001)
put(24,union(glow),.001)
put(68,(W(68)-block(-11,-53,-1,11,-36.1,8))+fixings)
# The slab stands on the landing in 003, 026 and plan 032, not in the upper flight.
# Retain the outlines of all three characters and the original mounting pads.
front=-46.161
deck=5.36;under=4.565
cap=block(-4.64,front,under,4.64,front+1.87,deck)
cap-=block(-4.65,front+.043,under-.005,4.65,front+.058,under+.015)
base=block(-4.48,front+.418,3,4.48,front+1.78,under-.04)
base+=block(-4.44,front+.452,under-.04,4.44,front+1.737,under)
pads=many(22,lambda a:a[2]>5.90)
delta=(0,front+.54+40.5,deck-5.99)
put(21,cap,.009)
put(22,base+pads.translate(delta),.003)
obj=O[103]
obj.location=Vector(obj.location)+Vector(delta)
changed.add(103);bpy.context.view_layer.update()
write_note('lights.csv',[['side','position','riser','X','Z','ground_Y','top_Y'],*records])
print('LIGHT STATIONS',records[:6])

