import struct
def read():
 with open('base.bin','rb') as f:
  while b:=f.read(1):
   key=f.read(b[0]).decode()
   r,g,b,n=struct.unpack('<fffi',f.read(16))
   yield key,(r,g,b),list(struct.iter_unpack('<fff',f.read(n*12)))
if __name__=='__main__':
 for k,c,v in read():
  if any(a in k for a in ['Ivory','White','Reveal','openwork','Frame']):print(k,len(v),len(v)%36)
