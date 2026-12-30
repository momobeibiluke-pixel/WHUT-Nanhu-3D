"""Wrap the upper courtyard around the stairs and retain the continuous sixth-floor light."""
# Service risers retain outer faces. Shells bear on, not through, existing slabs and columns.
# Keep the slab bearing inside the wall. A 30 mm lip and brown band used to
# project through the stair interior on every intermediate storey.
rebate=union(block(x-3.2,z-1.78,.01,x+3.45,z+1.78,50) for x in (-27,27) for z in (-15.7,15.7))
slabs=W(27)-rebate;roof=W(32)
serviceVoid=union(extent(s*29.23,t*19.23,25.8,s*37.77,t*30.98,59.09) for s in [-1,1] for t in [-1,1])
service=W(85)-serviceVoid-slabs-roof-W(28)
put(85,service)
clear=[];jambs=[];cutwall=[];oldlights=[]
# Walls at the equipment level previously stopped at the floor. Continue to underside of roof.
for sx in [-1,1]:
 for sz in [-1,1]:
  x=27*sx;z=15.7*sz
  cutwall.append(block(x-3.28,z-1.906,-.02,x+3.56,z+1.906,50.01))
  for a in [-1,1]:
   jambs.append(extent(x-3.27,z+a*1.71,0,x+3.38,z+a*1.87,54.31))
  jambs.append(block(x+3.38,z-1.9,0,x+3.55,z+1.9,54.31))
  # Recessed court wall, short returns and a full-width turn out toward the outer corridor.
  # 1300 gross (1170 clear at the reveal); cut all layers from the same opening.
  clear.append(extent(sx*22.5,sz*13.40,25.799,sx*31.50,sz*18.21,54.31))
  jambs.append(extent(x-4.5,sz*13.4,25.8,x+4.5,sz*13.83,54.31))
  for u in [-1,1]:
   jambs.append(extent(x+u*4.5,sz*13.83,25.8,x+u*4.37,sz*16.95,54.31))
  oldlights.append(block(x-3.44,z-2,0,x+3.68,z+2,25.8))
opening=union(clear)
slabs=slabs-union(jambs)
put(27,slabs)
walls=((W(43)-union(cutwall))+union(jambs))-slabs-roof
put(43,walls)
lights=W(60)-union(oldlights)-walls
put(60,lights)
# 6F to roof. Keep the original court silhouette; reserve the stair volume first.
# The east inset motif was suspended 60 mm in front of its backing.
shade=union(q.translate((.06,0,0)) if q.bounding_box()[0]>33 else q for q in W(99).decompose())-opening-slabs-roof-service-W(94)
wall=W(93)-opening-slabs-roof-shade-W(94)
frames=W(92)-opening-slabs-roof-shade-wall
glazing=W(91)-opening-slabs-roof-shade-wall-frames
for i,q in [(99,shade),(93,wall),(92,frames),(91,glazing)]:put(i,q)
# Each fabric lantern has four real walls, the original patterned faces and four rail hangers.
def skirt(i,j):
 if i*j<0 and abs(i)>=4 and abs(j)==3:return 23.38
 if i*j<0 and abs(i)>=4 and abs(j)==2:return 21.64
 return 20.98
panels=[];clips=[]
for i in range(-5,6):
 for j in range(-3,4):
  x,y=i*3.65,j*3.55
  low=skirt(i,j)
  ring=block(x-1.35,y-1.35,low,x+1.35,y+1.35,25.4)-block(x-1.31,y-1.31,low-.02,x+1.31,y+1.31,25.42)
  panels.append(ring)
  # Spreader rails transfer from the fabric perimeter to actual primary grid lines.
  for t in (-1,1):
   a=y+t*1.33
   clips.append(block(x-1.35,a-.022,25.4,x+1.35,a+.022,25.433))
   for n in range(-15,16):
    u=n*1.525
    if abs(u-x)<1.31:clips.append(block(u-.033,a-.022,25.433,u+.033,a+.022,25.46))
   b=x+t*1.33
   v=round(y/1.49)*1.49
   clips.append(block(b-.022,v-.042,25.4,b+.022,v+.042,25.48))
put(86,union(panels))
# Translate entire patterned outlines. Align their backs to the real face, no clipping or rescaling.
dec=[]
for k in (87,88):
 parts=[]
 for f in W(k).decompose():
  x,y,z,X,Y,Z=f.bounding_box()
  i=round((x+X)/7.30);j=round((y+Y)/7.10)
  dy=(j*3.55+1.35-y) if (Y+y)*.5>j*3.55 else (j*3.55-1.35-Y)
  assert abs(dy)<.0021
  parts.append(f.translate((0,dy,skirt(i,j)-20.98)))
 dec.append(union(parts))
put(87,dec[0]);put(88,dec[1]-dec[0])
# Retain the whole light well. Relieve the two 500 mm deep bearing jambs at the slab edges.
# Downstand grid remains full depth over the opening. Guard posts seated on 6F slab.
rails=[];grids=[]
for part in W(90).decompose():
 x,y,z,X,Y,Z=part.bounding_box()
 if abs(z-25.82)<.005:
  # Original perimeter posts started 20 mm in the air.
  for q in range(-15,16):
   for sign in [-1,1]:
    rails.append(extent(q*1.53-.04,13.62*sign,25.8,q*1.53+.04,13.75*sign,25.835))
  for q in range(-9,10):
   for sign in [-1,1]:
    rails.append(extent(23.06*sign,q*1.50-.04,25.8,23.2*sign,q*1.50+.04,25.835))
  rails.append(part)
 elif z<25.5:grids.append(part)
 else:rails.append(part)
# Three omitted cross rails left 44 hanger ends without a member above.
# Derive missing stations from the source grid, not an arbitrary count of boxes.
existing={round((a[1]+a[4])/2/1.49) for a in B[90][:47] if a[3]-a[0]>2}
missing=union(block(-23,n*1.49-.014,25.48,23,n*1.49+.014,25.944) for n in range(-9,10) if n not in existing)
gframe=(union(grids+clips)+missing)-slabs-shade-walls
put(89,W(89)-missing-slabs-shade-walls)
put(90,gframe+(union(rails)-slabs-shade-wall-walls-frames-glazing))

