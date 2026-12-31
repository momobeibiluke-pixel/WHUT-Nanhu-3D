exec(open('Modeling/Library/V33/build.py').read().split('stage=sys.argv')[0])
lines=[]
for i,total in [(19,437),(97,8),(115,424)]:
 bm=bmesh.new();bm.from_mesh(O[i].data);n=0
 for v in bm.verts:
  if v.tag:continue
  todo=[v];ps=[]
  while todo:
   v=todo.pop()
   if v.tag:continue
   v.tag=True;ps.append(tuple(O[i].matrix_world@v.co));todo.extend(e.other_vert(v) for e in v.link_edges)
  a=np.array(ps);x,y,_=a.mean(0);w,d,h=np.ptp(a,axis=0);z=a[:,2].min()
  lines.append('   Cluster(new Vector3(%.3ff,%.3ff,%.3ff),%.3ff,%.3ff);'%(x,z+h*.88,y,(w+d)*.238,h*1.12))
  n+=1
 assert n==total
 bm.free()
p=Path('Assets/V29/Garden29.cs')
s=p.read_text().split('  // V33 canopy')[0]
p.write_bytes((s+"""  // V33 canopy positions from the connected crowns in the Blender source.
  foreach(var r in lib.parent.GetComponentsInChildren<MeshRenderer>()){
   string group=r.transform.parent.name;
   if(group=="Terrace planting" && (r.name=="Green"||r.name=="Olive"))r.enabled=false;
   if((group=="Terrace beds"||group=="Upper open court")&&(r.name=="Leaves"||r.name=="Sage"))r.enabled=false;
  }
"""+'\n'.join(lines)+'\n  Random.state=saved;\n }\n}\n').encode())

