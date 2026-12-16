"""One scene animation per preview, including both hand weight channels."""
import json,struct
from pathlib import Path
base=Path(__file__).parent.parent
for p in base.glob('*_Trabajo_*.glb'):
 data=p.read_bytes()
 magic,version,length,n,kind=struct.unpack_from('<5I',data)
 assert length==len(data) and magic==0x46546c67
 doc=json.loads(data[20:20+n])
 merged={'name':p.stem.split('_',1)[1],'channels':[],'samplers':[]}
 seen=set()
 for a in doc['animations']:
  offset=len(merged['samplers'])
  for channel in a['channels']:
   t=channel['target'];pair=(t['node'],t['path'])
   assert pair not in seen;seen.add(pair)
   channel['sampler']+=offset
   merged['channels'].append(channel)
  merged['samplers'].extend(a['samplers'])
 assert sum(1 for _,key in seen if key=='weights')==2
 assert len(doc['skins'])==1 and len(doc['meshes'])>=14
 doc['animations']=[merged]
 content=json.dumps(doc,separators=(',',':')).encode()
 content+=b' '*(-len(content)%4)
 p.write_bytes(struct.pack('<5I',magic,version,length+len(content)-n,len(content),kind)+content+data[20+n:])
 print(p.stem,len(merged['channels']))
