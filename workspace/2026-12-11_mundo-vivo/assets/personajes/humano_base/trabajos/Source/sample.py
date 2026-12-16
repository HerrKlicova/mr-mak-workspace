from pathlib import Path
import runpy, json,subprocess
root=Path(__file__).resolve().parent.parent/'2026-12-14'
helper=runpy.run_path('scripts/video-watch/extract.py')
for mp in root.glob('*.mp4'):
 d=mp.with_suffix('')
 frames=helper['extract_frames'](mp,[(f,f/24) for f in range(0,124,3)],d/'frames')
 meta=dict(input=mp.name,entity=mp.stem,threshold=0,max_frames=42,frame_count=len(frames),frames=frames)
 (d/'frames.json').write_text(json.dumps(meta))
 helper['make_report'](d,meta)
 subprocess.run(['ffmpeg','-loglevel','error','-y','-i',str(mp),'-vf','select=not(mod(n\\,8)),scale=252:144,tile=4x4','-frames:v','1',str(d/'overview.jpg')],check=True)
