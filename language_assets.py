#!/usr/bin/env python3
"""Generate matching outlined language badges with transparent padding."""
import hashlib, json, pathlib, subprocess, tempfile
ROOT = pathlib.Path(__file__).resolve().parent
FONT = '/System/Library/Fonts/Supplemental/Arial Black.ttf'
pack = json.loads((ROOT/'pack.json').read_text())
manifest = json.loads((ROOT/'assets-manifest.json').read_text())
for f in pack['filters']:
    if f['name'] not in ('TEL','TAM','HIN'): continue
    name=f['name']; dest=ROOT/'assets'/(f['id']+'.png')
    with tempfile.TemporaryDirectory() as td:
        tmp=pathlib.Path(td)/'glyph.png'
        subprocess.run(['magick','-size','240x100','xc:none','-font',FONT,'-pointsize','54','-gravity','center','-fill','white','-stroke','white','-strokewidth','3.2','-annotate','+0+0',name,'-stroke','black','-strokewidth','1.8','-annotate','+0+0',name,'-stroke','none','-annotate','+0+0',name,'-trim','+repage','-resize','x43',str(tmp)],check=True)
        width=int(subprocess.check_output(['magick','identify','-format','%w',str(tmp)]))
        subprocess.run(['magick',str(tmp),'-resize',f'{round(width*.88)}x43!','-bordercolor','none','-border','18x10','-depth','8','-define','png:compression-level=9',str(dest)],check=True)
    f['imageURL']='assets/'+dest.name
    manifest[f['id']]={'path':f['imageURL'],'sha256':hashlib.sha256(dest.read_bytes()).hexdigest()}
(ROOT/'pack.json').write_text(json.dumps(pack,indent=2,ensure_ascii=False)+'\n')
(ROOT/'assets-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
