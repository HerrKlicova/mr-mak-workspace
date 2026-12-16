from pathlib import Path
import json,re,html
from playwright.sync_api import sync_playwright
base=Path(__file__).parent
def read(n):return (base/n).read_text(encoding="utf-8-sig")
complaints=['Tirones tras actualizar','Lentitud al simular','Fallos al transportar recursos','Poca influencia política','Combates iniciales desiguales','Avisos difíciles de explicar','Plantas que tapan la vista','Cuesta aprender a jugar','Fabricación complicada','Recolección repetitiva','Una pieza bloquea el avance']
table=''
for line,comment in zip([l for l in read('MERCADO.md').splitlines() if l.startswith('| [')],complaints,strict=True):
 links=re.findall(r'\[([^\]]+)\]\(([^)]+)\)',line)
 (name,url),(_,ref)=links[:2]
 price=line.split('|')[2].strip().replace('.',',')
 table+=f'<tr><td><a href="{html.escape(url)}">{html.escape(name)}</a></td><td>{price} €</td><td><a href="{html.escape(ref)}">{comment}</a></td></tr>'
out=base/'index.html'
out.write_text(read('informe.template').replace('MARKETROWS',table).replace('/*SHARED*/',read('../../_shared/report.css')).replace('/*SYSTEM*/',read('../../_shared/report.js')).replace('/*CHARTS*/',read('charts.js').replace('DATASET',json.dumps(read('campanas.csv')))),encoding='utf-8')
with sync_playwright() as pw:
 b=pw.chromium.launch()
 page=b.new_page()
 errors=[]
 page.on('pageerror',lambda e: errors.append(str(e)))
 page.goto(out.as_uri())
 print(errors)
 for width in [390,768,1280]:
  for theme in ['light','dark']:
   page.emulate_media(color_scheme=theme)
   page.set_viewport_size(dict(width=width,height=920))
   page.select_option('#role','3')
   page.select_option('#seed','7')
   page.select_option('#field','2')
   page.locator('#time').press('Home')
   assert 'Mes 0 de 120' in page.inner_text('#when')
   assert page.locator('svg').count()>=10 and page.locator('#results tr').count()==20
   assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
   print(width,theme,page.evaluate('getComputedStyle(document.body).backgroundColor'))
 assert not errors,errors
 page.emulate_media(media='print',color_scheme='light')
 page.set_viewport_size(dict(width=794,height=1123))
 page.evaluate('redraw()')
 print(page.evaluate('[...document.querySelectorAll("article")].map(x=>x.offsetHeight)'))
 page.pdf(path=str(base/'Mundo-Vivo-M7.pdf'),prefer_css_page_size=True,print_background=True)
 b.close()
