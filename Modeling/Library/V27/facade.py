import sys,pickle
sys.path.insert(0,'../../../V12/deps')
import numpy as np,manifold3d as m
from source9 import read
from changes import revise
V={int(k.split('|')[0]):v for k,c,v in read()}
M=m.Manifold
def merge(parts):
 a=M.batch_boolean(parts,m.OpType.Add).simplify(.0001)
 print(a.status(),a.num_tri(),len(a.decompose()))
 b=a.to_mesh();return [tuple(p) for p in b.vert_properties[b.tri_verts.flatten()]]
parts=[];out={}
from envelope import envelope
parts=envelope(M)
out[102]=merge(parts)
cache=pickle.load(open('../V23/union.pkl','rb'))
cache[102]=[tuple(map(float,p)) for p in out[102]]
pickle.dump(cache,open('union.pkl','wb'))
