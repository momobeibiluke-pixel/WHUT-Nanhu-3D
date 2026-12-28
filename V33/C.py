# 031/043. Maintain existing datum and external footprint.
sides=(-1,1)
def pair(*args):return union(mirror(*args,s) for s in sides)
entry=pair(22.5,31.5,33,48,0,3.2)+pair(22.5,31.5,38.25,48,0,8)
plinth=mesh(26)-entry-block(-22.5,33,0,22.5,34.216,5.72)
assert (plinth^entry).volume()<1e-6
replace(26,plinth)
deck=block(-22.5,34.215,5.72,22.5,45.215,6.1)
wall=block(-22.5,44.915,0,22.5,45.215,5.72)
wall+=pair(22.2,22.5,34.215,44.915,0,5.72)-pair(22,23,35,37.6,0,2.8)
wall+=pair(13.38,13.62,37.8,44.915,0,5.72)
wall+=pair(4.2,4.8,38,38.6,0,5.72)
pod=deck+wall+block(-22.5,34.215,-.605,22.5,45.215,0)
replace(77,pod)
# Lower vestibules. Clear through lanes, separate frame from glass.
metal=pair(22.5,31.5,34.39,34.53,2.64,2.76)
for a in [22.56,24.08,25.6,28.4,29.92,31.44]:
 metal+=pair(a-.06,a+.06,34.39,34.53,0,3.2)
panes=pair(22.5,31.5,34.44,34.48,0,3.2)-pair(25.6,28.4,34,35,0,2.7)-metal
replace(75,mesh(75)+metal)
replace(74,mesh(74)+panes)
# Keep two door axes per side. No conjectural underground through-route.
rooms=pair(13.42,13.58,17.6,33,0,5.71)+pair(22.42,22.58,17.6,33,0,5.71)
rooms+=block(-22.58,32.82,0,22.58,33,5.71)+block(-22.58,17.6,0,22.58,17.78,5.71)
rooms+=pair(13.58,22.42,25.7,25.86,0,5.71)
for y in [19,27,30.6]:rooms-=pair(13,23,y,y+1.55,0,2.55)
for x in [10,18.15]:rooms-=pair(x,x+1.8,17,34,0,2.55)
replace(43,mesh(43)+(rooms-mesh(28)))
(R/'dimensions.csv').write_text('part,Xmin,Xmax,Ymin,Ymax,Zmin,Zmax,source\ncentral,-22.5,22.5,34.215,45.215,5.72,6.1,043+existing\nwest,-31.5,-22.5,33,38.25,0,3.2,043 approx\neast,22.5,31.5,33,38.25,0,3.2,043 approx\npassage,25.66,28.34,34.39,34.53,0,2.64,proxy both sides\n')
