const fs=require('fs'),D=require("./decoder.cjs");
(async()=>{await D.ready;let f=fs.readFileSync(process.argv[2]+".glb"),n=f.readUInt32LE(12),j=JSON.parse(f.subarray(20,20+n)),b=f.subarray(28+n),all=[];
for(let v of j.bufferViews){let out=Buffer.alloc(v.byteLength),e=v.extensions?.EXT_meshopt_compression;if(e)D.decodeGltfBuffer(out,e.count,e.byteStride,b.subarray(e.byteOffset,e.byteOffset+e.byteLength),e.mode,e.filter);else b.copy(out,0,v.byteOffset||0,(v.byteOffset||0)+v.byteLength);v.byteOffset=all.reduce((a,x)=>a+x.length,0);v.buffer=0;delete v.extensions;all.push(out,Buffer.alloc((4-out.length%4)%4))}
b=Buffer.concat(all);j.buffers=[{byteLength:b.length}]; for(let k of ['extensionsRequired','extensionsUsed'])j[k]=j[k].filter(x=>x!='EXT_meshopt_compression');let s=JSON.stringify(j);s+=' '.repeat((4-s.length%4)%4);let h=Buffer.alloc(20),c=Buffer.alloc(8);[0x46546c67,2,28+s.length+b.length,s.length,0x4e4f534a].forEach((a,i)=>h.writeUInt32LE(a,i*4));c.writeUInt32LE(b.length);c.writeUInt32LE(0x004e4942,4);fs.writeFileSync("D"+process.argv[2]+".glb",Buffer.concat([h,Buffer.from(s),c,b]));console.log(j.images,j.materials);
})();

