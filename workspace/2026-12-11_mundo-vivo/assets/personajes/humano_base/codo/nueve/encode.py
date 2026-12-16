from pathlib import Path
src=(Path('../octava/encode.py')).read_text(encoding="utf-8-sig")
exec(src[:src.index("label('V6")].replace('v{v}','g{v}').replace('394','300').replace('[6,8]','[46,35]'))
label('V8     /     46 mm',35,24,'0xCBD3DD')
label('V8     /     35.5 mm',835,24,'0xffbc69')
label('MUNDO VIVO     /     D-084',35,748,'0x9FB5CB')
for start,stop,name in [(0,62,'Approach'),(63,112,'Grip'),(113,136,'Thumb over index'),(137,299,'360°   /   Grip inspection')]:label(name,835,748,'0xF5F2ED',f'between(n,{start},{stop})')
sp.run(args+seq(46)+seq(35)+['-filter_complex',f]+end+['Grip-46-35.mp4'],check=True)
sp.run(args+['-ss','4.2','-i','Grip-46-35.mp4','-vf','scale=960:-1','-frames:v','1','Compare.png'],check=True)
