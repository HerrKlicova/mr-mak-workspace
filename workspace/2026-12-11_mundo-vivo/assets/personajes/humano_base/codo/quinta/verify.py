from playwright.sync_api import sync_playwright
from pathlib import Path
import numpy as np
rows=np.array([list(map(float,l.split()[1:])) for l in open('Trial.log',encoding='utf-8',errors='ignore') if l.startswith('CHECK ')])
print('max',rows.max(axis=0))
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='chrome',headless=True)
 p=b.new_page()
 for width,scheme in [(390,'light'),(768,'dark'),(1440,'light')]:
  p.set_viewport_size(dict(width=width,height=820))
  p.emulate_media(color_scheme=scheme)
  p.goto(Path('../cuarta/Motion.html').resolve().as_uri())
  p.locator('summary').click()
  p.wait_for_function("Array.from(document.querySelectorAll('video')).every(v=>v.readyState>=1)",timeout=6000)
  print(width,p.evaluate("Array.from(document.querySelectorAll('video')).map(v=>Math.round(v.duration))"),p.evaluate("document.body.scrollWidth"))
  for video in p.locator('video').all():
   video.evaluate("v=>v.play()")
   video.evaluate("v=>new Promise(r=>v.requestVideoFrameCallback(()=>{v.pause();r()}))")
 b.close()
