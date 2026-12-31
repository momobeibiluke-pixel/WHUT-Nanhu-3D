"""Only architectural seats, stops and supports. No changes to planting, lighting or materials."""
# 78 linear fittings are below the ceiling. Clamp to the two actual slab soffits.
rods=[]
for obj in W(72).decompose():
 x,y,z,X,Y,Z=obj.bounding_box()
 if abs(Y-y-1.95)>.001:continue
 top=11.11 if z<11 else 15.91
 assert 0.11<top-Z<.16
 for t in [y+.246,Y-.246]:
  u=(x+X)/2
  rods.append(block(u-.011,t-.011,Z,u+.011,t+.011,top))
assert len(rods)==156
put(71,(W(71)+union(rods))-W(69))
# North door: retain original handles. The two pairs need standoffs on the glass.
handles=W(81);rtn=[]
for q in handles.decompose():
 x,y,z,X,Y,Z=q.bounding_box();u=(x+X)/2
 for t in [z+.081,Z-.081]:
  rtn.append(block(u-.017,32.66,t-.018,u+.017,y+.004,t+.018))
  rtn.append(block(u-.026,32.66,t-.028,u+.026,32.672,t+.028))
put(81,handles+union(rtn),.0015)
# The original bronze graphics were 4 mm in front of their matching backing.
endcaps=W(78).decompose()
assert len(endcaps)==135
put(78,union(q.translate((0,-.004,0)) if q.bounding_box()[1]>36.702 else q for q in endcaps),.001)
# North beam bottom sits on the stone landing. Define a pocket for the illuminated head.
put(76,W(76)-W(77),.008)
header=W(82)-W(83)
put(82,header,.002)
jamb=W(79)-header
put(79,jamb,.002)
door=W(80)-header-jamb
put(80,door,.002)
nv=W(75)-header-jamb-door-W(102)-W(64)
ng=W(74)-nv-W(102)-W(64)-W(63)
put(75,nv);put(74,ng)
put(84,W(84)-door-jamb-ng-nv)
# Entrance mat is cut at the static jamb. Never re-cut around the sliding door in its open position.
put(73,W(73)-W(63)-W(64)-W(69))
# Keep the existing split moving leaves and their collision geometry. Ease the fixed mullion channels.
put(64,W(64)-W(69)-W(26))
# 14 light standards: two side cheeks and inset lens seated on original steel shoe.
# Base extends 24 mm into paving. Make its shallow pocket while preserving all step levels.
fixings=W(68)^block(-10,-52,-.3,10,-36,7)
assert len(fixings.decompose())==14
put(13,W(13)-fixings,.001)
stems=W(16)-W(13)-fixings
put(16,stems,.0015)
put(23,W(23)-stems-W(13)-fixings,.001)
put(24,W(24)-stems-W(17),.001)
put(25,W(25)-W(14)-W(22))
# Planter edge has a real return at the paved terrace (no change to beds or grass).
put(26,W(26)-W(14))
# Resolve vertical through-lines at the roof edge and curtain wall cheeks.
# Stop the service block below the fascia, roof plate inside the white perimeter.
env=W(102)
put(32,W(32)-env)
put(85,W(85)-env)
stop=env+W(85)+W(32)
# Lateral screen support plates and end studs are seated at their masonry and bracket rebates.
for i,j,relief in [(6,7,104),(11,12,108)]:
 plate=W(i)-env-W(relief)
 stud=W(j)-env-plate-W(relief)
 put(i,plate,.006 if i==6 else 0)
 put(j,stud,.006 if i==6 else 0)
# Continuous corner posts, one pane thickness. Preserve the opening of each screen.
side=[]
for i,j,k in [(3,4,6),(8,9,11)]:
 f=W(j)-stop-W(k)
 g=W(i)-stop-W(k)-f
 put(j,f);put(i,g);side.append(f)
returns=union(side)
for i,j in [(0,1),(100,101)]:
 f=W(j)-stop-returns
 g=W(i)-stop-returns
 put(i,g);put(j,f)
# Physical connection of the bronze support frame at the west cantilever.
put(108,W(108)-env,.002)
# Leave planting untouched; interrupt the roof trim at the existing tree wells.
put(94,W(94)-W(96))

