"""Plan 032 specifies three outward-opening pairs at both portals.
Frame, glazing and pull of each leaf share a Blender hinge. World X,Y(plan),Z(up).
"""
# Existing upper panes and cladding stay fixed. Cut the six moving blanks out of each side.
fixedSouth=many(69,lambda q:q[2]>8.98 or q[0]>3 or q[3]<-3)
fixedNorth=W(80)^block(-3.5,32,cast(8.91),3.5,33.4,12)
northFrame=W(79)^block(-3.5,32,cast(8.91),3.5,33.4,12)
southFrame=W(68)^block(-12,-53,0,12,-36,7)
put(69,fixedSouth)
put(80,fixedNorth)
# Restore a solid seat for pivots. Replace former sliding track, channel and recesses.
housing=W(71)-block(-6.15,-27.2,5.9,6.15,-26.91,6.11)
housing+=block(-3.035,-27.045,cast(8.993),3.035,cast(-26.835),9.076)
housing=housing-fixedSouth-W(64)-W(72)
put(71,housing)
# Continuous entrance mats actually rest on the floor. All moving bottom edges sit above the mats.
# Keep existing threshold levels, no plate floating over the opening.
flaps=[];leafMeshes={};moving={};staticFrames={};framesBySide={}
def framePart(x,X,dep,d,h,H):
 return block(min(x,X),dep-d/2,h,max(x,X),dep+d/2,H)
def subpanel(i,template,stockPart,code,p,org,rad):
 piece(i,code,template,stockPart,p,org,rad)
 leafMeshes[i]=stockPart
for side,depth,top in [('South',-26.976,cast(8.993)),('North',32.727,cast(8.76))]:
 south=(side=='South')
 letter=side[0]
 bases=(68,69,70) if south else (79,80,81)
 panelTop=top-.022
 sill=6.018;panelLow=6.039
 fixed=[framePart(-3,3,depth,.180,6,sill)]
 pins=[]
 # The two intermediate posts separate PAIRS. There is no fixed bar at a pair's meeting stile.
 for x in (-2.974,-1.,1.,2.974):
  fixed.append(framePart(x-.026,x+.026,depth,.116,sill,top))
  # thin metal strips return from the rebated opening to the curtain-wall jamb
  if abs(x)>2.8:
   y0,y1=sorted((depth+(.058 if south else -.058),cast(-26.90) if south else cast(32.66)))
   fixed.append(block(x-.026,y0,sill,x+.026,y1,top))
 for pairIdx,c in enumerate([-2,0,2]):
  for leafIdx,sgn in enumerate((1,-1)):
   leafNum=2*pairIdx+leafIdx
   num=leafNum+(0 if south else 6)
   ident=400+num*3
   pivotX=c-sgn*(.909 if abs(c-sgn)>2.5 else .935)
   pivot=(pivotX,depth,sill)
   # Offset top and floor pivots with flush sockets. Bearings share the stile axis.
   for bottom,upper in [(sill,panelLow),(panelTop,top)]:
    pins.extend([bore(pivotX,depth,bottom,upper,.011),bore(pivotX,depth,bottom,bottom+.005,.018)])
   a,b=sorted((pivotX-.017*sgn,c-.006*sgn))
   # Four-sided folded edge with bottom shoe. The pane is seated against its own perimeter.
   z=panelLow+.076;Z=panelTop-.048
   left=a+(.034 if sgn>0 else .018)
   right=b-(.018 if sgn>0 else .034)
   frame=framePart(a,b,depth,.042,panelLow,panelTop)-framePart(left,right,depth,.06,z,Z)
   glass=framePart(left,right,depth,.016,z,Z)
   straps=[]
   for sign in (-1,1):
    # Both pulls move with their panel; stepped escutcheons and circular U-return.
    x=c-.102*sgn;face=depth+sign*.008;hold=depth+.094*sign
    straps.append(bore(x,hold,6.83,7.985,.015,20))
    for h in [6.91,7.905]:
     y,Y=sorted([face,hold])
     straps.append(cross(x,y,h,Y,.011,16))
     y,Y=sorted([face,face+sign*.009])
     straps.append(cross(x,y,h,Y,.025,20))
    # Small corner covers are on the frame surface, not floating in the glazing.
    x,X=sorted((pivotX-.014*sgn,pivotX+.137*sgn))
    for h,H in [(panelLow+.008,z-.008),(Z+.007,panelTop-.006)]:
     straps.append(framePart(x,X,depth+.0235*sign,.005,h,H))
   metal=union(straps)
   parent=bpy.data.objects.new(f'{side} hinge {leafNum+1:02d}',None)
   O[bases[0]].users_collection[0].objects.link(parent)
   parent.location=pivot;parent.empty_display_type='PLAIN_AXES';parent.empty_display_size=.085
   parent['outward_degrees']=(-1 if south else 1)*sgn*85.0
   parent['pair']=pairIdx+1
   lim=parent.constraints.new('LIMIT_ROTATION');lim.owner_space='LOCAL'
   lim.use_limit_x=lim.use_limit_y=lim.use_limit_z=True
   theta=math.radians(parent['outward_degrees'])
   lim.min_z=min(0,theta);lim.max_z=max(0,theta)
   for j,(tpl,m,name,rad)in enumerate(zip(bases,[frame,glass,metal],['Frame','Clear','Brass'],[.0014,.0007,.00055])):
    subpanel(ident+j,tpl,m,f'{side} hinged {leafNum+1:02d}|{name}',parent,pivot,rad)
   flaps.append([num,side,pairIdx+1,leafIdx+1,ident,pivotX,sill,depth,-parent['outward_degrees'],round(b-a,5),round(panelTop-panelLow,5)])
   moving[num]=(union([frame,glass,metal]),pivot,parent['outward_degrees'])
 frame=union(fixed)
 shafts=union(pins)
 if south:
  frame=(frame+southFrame)-W(64)-W(69)-W(71)
  put(68,frame,.0012)
  put(70,shafts,.00045)
  mat=block(-6.85,-27.815,6,6.85,-25.845,6.014)-frame-W(63)-W(64)-fixedSouth
  put(73,mat,.0015)
 else:
  frame=(northFrame+frame)-W(75)-W(74)-W(82)-W(80)-W(83)
  put(79,frame,.0012)
  put(81,shafts,.00045)
  mat=block(-6.85,31.765,6,6.85,33.045,6.014)-frame-W(74)-W(75)
  put(84,mat,.0015)
 framesBySide[letter]=frame
# Bridge the 100 mm mismatch between the northern deck and the original 6 m floor.
# Beveled landing through the entire unobstructed corridor, in the footprint of the existing ring.
# Leave a level apron beyond the longest leaf, grade the last part into the north deck.
edge=cast(34.215);zmax=cast(6.1)
ramp=hull([(x,y,z)for x in (-7.1,7.1) for y,z in [(33.775,6),(35.055,6),(35.055,zmax)]])
put(26,(W(26)+(ramp^block(-8,33,5,8,edge,7)))-W(18))
put(77,(W(77)-block(-7.1,edge,6,7.1,35.055,6.14))+(ramp^block(-8,edge,5,8,36,7)))
write_note('hinges.csv',[['leaf','facade','pair','withinPair','meshID','pivotX','pivotY','pivotZ','unityYaw','width','height'],*flaps])
print('HINGES',len(flaps))

