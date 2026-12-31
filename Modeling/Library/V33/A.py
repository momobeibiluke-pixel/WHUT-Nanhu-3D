# Grid surveyed from 032. Centre on the midpoint of the outermost side axes.
import csv
ys=[32.25,24.75,17.25,8.25,-.75,-9.75,-17.25,-24.75,-32.25]
pixels=[314,406,499,610,721,832,925,1018,1111]
widths={-1:[1.04,.90,1.02,.96,.96,.96,1.02,.92,1.08],1:[1.12,.96,1.04,.96,.96,.96,1.04,.96,1.12]}
with (R/'axes.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow('侧,序号北向南,032像素列,像素行,端点定标Y,设计Y,原65中心Y,原减设计,新轴Y,新饰面宽估计,依据'.split(','))
 for side in (-1,1):
  for j,y in enumerate(ys):
   ref=32.25-(pixels[j]-314)*64.5/797
   oldY=(4-j)*7.62 if side>0 else {7:-24.95,8:-32.18}.get(j)
   assert abs(ref-y)<.17
   w.writerow(['西' if side<0 else '东',j+1,348 if side<0 else 1350,pixels[j],round(ref,3),y,oldY,None if oldY is None else round(oldY-y,3),y,widths[side][j],'032轴网，004/006外包推定'])
# Replace the low window strip independently of the upper facade.
posts=mesh(65);frames=mesh(64);glass=mesh(63)
inner=mesh(28);walls=mesh(43);trim=[];panels=[];supports=[];rooms=[];sills=[]
for side in ([-1] if demo else [-1,1]):
 def q(x,X,y,Y,z=6,Z=11.4):return mirror(x,X,y,Y,z,Z,side)
 end=-16.74 if demo else 32.66
 posts=posts-q(38,45,-33,end,5,12)
 inner=inner-q(35,37,-33,end,5.9999,11.121)
 frames=frames-q(38.41,45,-32.9,end,5.96,11.401)
 glass=glass-q(38.41,45,-32.9,end,5.96,11.401)
 active=range(6,9) if demo else range(9)
 for j in active:
  y=ys[j];w=widths[side][j]/2
  supports.append(q(40.03,40.97,y-w,y+w))
  trim.extend([q(40.015,40.995,y-w-.014,y+w+.014,6,6.105),q(40.025,40.975,y-w-.005,y+w+.005,11.29,11.4)])
 for j in active:
  if j==8:continue
  lo=ys[j+1]+widths[side][j+1]/2;hi=ys[j]-widths[side][j]/2
  n=6 if ys[j]-ys[j+1]>8 else 5
  panels.append(q(40.03,40.062,lo,hi,6.17,11.32))
  sills.append(q(39.84,40.15,lo,hi,6,6.17))
  for k in range(n+1):
   y=lo+.028+(hi-lo-.056)*k/n
   trim.append(q(39.973,40.12,y-.028,y+.028,6.17,11.4))
  for z,Z in [(6.17,6.215),(6.895,6.94),(8.978,9.022),(10.18,10.225),(11.31,11.4)]:
   trim.append(q(39.973,40.12,lo,hi,z,Z))
 for y in ([-32.75] if demo else [-32.75,32.61]):
  panels.append(q(38.41,40.03,y-.016,y+.016))
  for x in (38.43,40.0):trim.append(q(x-.03,x+.03,y-.06,y+.06))
  for z,Z in [(6,6.065),(6.885,6.935),(8.975,9.025),(10.175,10.225),(11.335,11.4)]:trim.append(q(38.41,40.03,y-.055,y+.055,z,Z))
 if demo:panels.append(q(38.41,40.04,end-.04,end))
 rooms.append(q(39,40.03,-32.7,end,11.11,11.4))
 # Window-end rooms. Openings face the circulation strip, kept clear of stairs.
 for sy in ([-1] if demo else [-1,1]):
  def wall(x,X,y,Y,z=6,Z=11.11):
   l,h=sorted([sy*y,sy*Y]);rooms.append(q(x,X,l,h,z,Z))
  wall(31.43,31.57,17.25,20.15);wall(31.43,31.57,21.6,32.55)
  wall(31.43,31.57,20.15,21.6,8.5)
  wall(31.57,39.97,24.68,24.82)
  wall(31.57,34.8,17.18,17.32);wall(36.35,39.97,17.18,17.32)
  wall(34.8,36.35,17.18,17.32,8.55)
  wall(30.22,31.43,13.9,14.05)
  wall(31.43,31.57,13.9,17.25)
# Recessed lobbies and independent lower openings.
w=union(rooms)
for side in ([-1] if demo else [-1,1]):
 for sy in ([-1] if demo else [-1,1]):
  y,Y=sorted([sy*26.4,sy*27.85]);w=w-mirror(31.3,31.7,y,Y,5.95,8.5,side)
replace(65,posts+union(supports),.006)
replace(28,inner)
replace(43,walls+w)
metal=union(trim)
replace(64,frames+metal)
replace(63,(glass+union(panels))-metal)
replace(26,mesh(26)+union(sills))

