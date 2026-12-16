import struct,json
from pathlib import Path
p=Path(__file__).parent/'ARQ_Hald_ParedVentana_Entramado.glb'
data=p.read_bytes()
n=struct.unpack_from('<I',data,12)[0]
j=json.loads(data[20:20+n])
if len(j['animations'])==2:
 a,b=j['animations']
 for c in b['channels']:c['sampler']+=len(a['samplers'])
 a['name']='Abrir y cerrar'
 a['channels']+=b['channels'];a['samplers']+=b['samplers']
 j['animations']=[a]
 h=json.dumps(j,separators=(',',':')).encode()
 h+=b' '*(-len(h)%4)
 p.write_bytes(struct.pack('<4sIII4s',b'glTF',2,len(data)-n+len(h),len(h),b'JSON')+h+data[20+n:])
assert len(j['animations'])==1 and len(j['animations'][0]['channels'])==2

