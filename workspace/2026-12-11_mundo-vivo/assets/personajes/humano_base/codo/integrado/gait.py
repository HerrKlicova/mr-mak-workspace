import urllib.request as u, zipfile,io,os
url='https://ndownloader.figshare.com/files/68194516'
def part(i,j):
 r=u.urlopen(u.Request(url,headers={'Range':f'bytes={i}-{j}'}),timeout=14)
 print(r.status,r.headers.get('Content-Range'))
 if r.status!=206:raise RuntimeError('No range support')
 return r.read()
a=part(686716664-1450000,686716663)
f=zipfile.ZipFile(io.BytesIO(a));print(len(f.namelist()),[x for x in f.namelist() if 'ang' in x.lower()][:6])
import struct,zlib
def read(name):
 i=f.getinfo(name);pos=i.header_offset+685266664
 b=part(pos,pos+i.compress_size+256)
 N,M=struct.unpack_from('<HH',b,26);d=zlib.decompress(b[30+N+M:],-15);assert zlib.crc32(d)==i.CRC
 return d
for tag in ['OC','T05']:
 d=read('51subjs/WBDS01walk'+tag+'ang.txt')
 print(len(d),d[:480],d[-100:])
 open(os.environ['TEMP']+'/mv-'+tag+'.txt','wb').write(d)
