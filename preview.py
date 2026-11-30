#!/usr/bin/env python3
import json, pathlib, subprocess, tempfile, concurrent.futures
ROOT=pathlib.Path(__file__).resolve().parent
pack=json.loads((ROOT/'pack.json').read_text()); fs={f['name']:f for f in pack['filters']}
font='/System/Library/Fonts/Helvetica.ttc'

def run(args): subprocess.run(['magick']+list(map(str,args)),check=True,capture_output=True)
with tempfile.TemporaryDirectory() as td:
 tmp=pathlib.Path(td)
 def tile(f):
  dest=tmp/(f['id']+'.png'); args=['-size','144x68','xc:#101114','-fill','none','-stroke','#858283','-strokewidth','1','-draw','roundrectangle 5,5 138,44 5,5','-stroke','none']
  if f.get('imageURL'): args+=['(',ROOT/f['imageURL'],'-resize','118x30',')','-gravity','north','-geometry','+0+10','-composite']
  else: args+=['-font',font,'-fill','white','-pointsize','18','-gravity','north','-annotate','+0+14',f['name']]
  args+=['-font',font,'-fill','#b7bbc4','-pointsize','11','-gravity','south','-annotate','+0+5',f['name'],dest]; run(args); return dest
 with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool: list(pool.map(tile,pack['filters']))
 def sheet(filters,name,cols=6):
  paths=[tmp/(f['id']+'.png') for f in filters]; run(['montage','-font',font,*paths,'-tile',f'{min(cols,len(paths))}x','-geometry','+3+3','-background','#101114',ROOT/'docs'/name])
 for g in pack['groups']: sheet([f for f in pack['filters'] if f['groupId']==g['id']],g['id']+'.png')
 sheet([fs[n] for n in ['4K','Remux','DV','Atmos','7.1','HEVC','TEL']],'example-cinema.png',7)
 sheet([fs[n] for n in ['FHD','WebDL','HDR10+','Atmos','5.1','TAM','HIN']],'example-streaming.png',7)
print('Generated 12 dark-background preview sheets from actual artwork.')
