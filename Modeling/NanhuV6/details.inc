# Central 3 stepped reading platforms and their side steps, plan 32.
for j,h in enumerate([1.5,3,4.5]):
 z=-13.5+9*j
 box('Oak',-13.3,13.3,z,z+9,0,h-.11)
 box('Paving',-13.3,13.3,z,z+9,h-.11,h)
 for sign in [-1,1]:
  x=sign*14.25
  for i in range(10):
   y=h-1.5+(i+1)*.15
   box('Oak',x-.95,x+.95,z+i*.3,z+i*.3+.3,0,y)
  box('Paving',x-.95,x+.95,z+3,z+9,0,h)
  rail((x+sign*.84,h-1.5,z),(x+sign*.84,h,z+3))
 # parallel tables, end panels and lamp strips
 for m in [-1,1]:
  for row in [0,1]:
   x=m*6.5;zz=z+2+3.55*row
   box('Oak',x-5.3,x+5.3,zz-.57,zz+.57,h+.72,h+.79)
   for l in [-5,0,5]:
    box('Wood',x+l-.07,x+l+.07,zz-.52,zz+.52,h,h+.73)
    box('Brass',x+l-.029,x+l+.029,zz-.029,zz+.029,h+.72,h+1.29)
   box('Light',x-5,x+5,zz-.045,zz+.045,h+1.26,h+1.34)
   for i in range(7):
    for d in [-1,1]:
     xx=x+(i-3)*1.45;b=zz+d*.96
     box('Stone',xx-.24,xx+.24,b-.24,b+.24,h+.39,h+.46)
     box('Ivory',xx-.24,xx+.24,b+.21*d-.03,b+.21*d+.03,h+.43,h+.93)
     for l in [-.18,.18]:box('Frame',xx+l-.024,xx+l+.024,b-.16,b+.16,h,h+.4)
 for x in (-12.92,12.92):
  box('Oak',x-.22,x+.22,z,z+9,h,h+1.02)
  box('Light',x-.23,x+.23,z+.1,z+8.9,h+.93,h+.985)
flush('06 Reading platforms')
# Casework groups following the 2F and 3F plans. No claimed count of books or seats.
for side in [0,1]:
 for k in range(1,4):
  y=levels[k]
  for x in [-12,-9,-6,-3,0,3,6,9,12]:
   z=-25.2 if side==0 else -20
   box('Oak',x-.22,x+.22,z,z+4.8,y,y+1.75)
   for ss in [-1,1]:
    for j in range(4):
     box('Shade',x+ss*.23-.022,x+ss*.23+.022,z+.06,z+4.74,y+.13+j*.408,y+.45+j*.408)
  for x in [-30,-20,-10,0,10,20,30]:
   for z in [-28,-17]:
    box('Light',x-3,x+3,z-.07,z+.07,levels[k+1]-.4,levels[k+1]-.3)
flush('07 Shelves and ceiling lights')
# clear areas where occupants see from the door to circulation
for side in [0,1]:
 z=-Z+3.45
 for a,b in [(-38.5,-6.9),(6.9,38.5)]:
  glass(a,b,z,6,11.4,18,3)
 half=13.0 if side==0 else 22.5;top=25.8 if side==0 else 21
 glass(-half,half,z,11.4,top,round(half*1.25),6)
 for sign in [-1,1]:
  for u in [7.45,9.15]:
   x=sign*u
   box('Wood',x-.41,x+.41,-Z+.85,-Z+2,6,top)
  x=sign*(half+.1)
  box('Ivory',x-.23,x+.23,-Z,-Z+3.5,6,top)
 for k in range(3 if side==0 else 2):
  yy=top-k*4.35
  for n in range(-8,9):
   x=n*1.46;d=-Z+.1+k*.55
   box('Wood',x-.33,x+.33,d,z,yy-3.82,yy)
   box('Cap',x-.34,x+.34,d-.12,d,yy-3.82,yy-3.14)
   for j in range(3):
    b=.27-j*.078
    box('Wood',x-b,x+b,d-.16,d-.12,yy-3.48+b-.037,yy-3.48+b)
    box('Wood',x-b,x-b+.037,d-.16,d-.12,yy-3.48-b,yy-3.48+b)
    box('Wood',x-b,x+b,d-.16,d-.12,yy-3.48-b,yy-3.48-b+.037)
  box('Wood',-12.5,12.5,z-.65,z,yy-4.04,yy-3.78)
 if side:box('Ivory',-22.5,22.5,-Z-9,-Z+2,0,6.1)
 flush(('North' if side else 'South')+' portal')
 # door group
 for i in range(-4,5):
  x=i*1.7
  box('Frame',x-.052,x+.052,z-.15,z+.08,6,11.4)
 for y in [6.04,9.1,9.38,10.39,11.32]:
  box('Frame',-6.9,6.9,z-.18,z+.09,y-.04,y+.04)
 for i in range(-4,4):
  a=i*1.7+.07;b=a+1.56
  box('Clear',a,b,z-.05,z,9.15,11.35)
  box('Clear',a,b,z-.12,z-.08,6.1,9.05)
  for x in [a,b]:box('Brass',x-.035,x+.035,z-.16,z-.05,6.1,9.06)
  for y in [6.12,7.24,8.99]:box('Brass',a,b,z-.16,z-.07,y,y+.055)
  if i in [-3,-2,-1,0,1,2]:
   x=a+.16 if i%2 else b-.16
   box('Brass',x-.032,x+.032,z-.37,z-.31,6.69,7.85)
   for y in [6.8,7.72]:box('Brass',x-.03,x+.03,z-.35,z-.09,y,y+.06)
 box('Shade',-6.94,6.94,z-.54,z+.45,9.12,9.38)
 box('Light',-6.52,6.52,z-.56,z-.54,9.19,9.225)
 box('Mat',-6.85,6.85,z-.97,z+1,6.01,6.036)
 flush(('North' if side else 'South')+' doors')
side=0
# retain the roof court and clerestory. Remove solid floor masses.
for side in [0,1]:
 for x in [-38,29]:
  box('Stone',x,x+9,-Z+5,-17,25.8,59.35)
 for x in [-31.5,-25,24,31.5]:
  box('Stone',x,x+.3,-Z+4,-17.5,54.6,55.23)
 box('Stone',-38,38,-Z+3.56,-Z+4,54.6,55.05)
flush('08 Roof cores')
side=0
old=(out/'atrium.py').read_text(encoding='utf8')
exec(old[old.index('# Fabric baffles'):old.index("flush('Green baffles')")])
# contrasting key borders at baffle hem
for i in range(-5,6):
 for j in range(-3,4):
  x=i*3.65;z=j*3.55
  for sign in [-1,1]:
   for k in range(2):
    a=x-1.25+k*1.29;b=z+sign*1.36
    for c,d,e,g in [(0,1.19,0,.09),(0,.095,0,1.12),(0,1.08,1.04,1.13),(.98,1.08,.29,1.08),(.3,1.08,.29,.38),(.3,.4,.34,.79),(.3,.76,.7,.79)]:
     box('Mint',a+c,a+d,b-.012,b+.012,21.12+e,21.12+g)
flush('09 Patterned baffles')
exec(old[old.index('# Six floor skylight'):old.index('f.close()')])
f.close()
print(count,groups)

