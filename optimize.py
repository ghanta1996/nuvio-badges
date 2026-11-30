#!/usr/bin/env python3
"""Generate content-addressed, TV-sized PNGs while preserving source artwork."""
import concurrent.futures, hashlib, json, pathlib, shutil, struct, subprocess, tempfile
ROOT=pathlib.Path(__file__).resolve().parent
PACK=ROOT/'pack.json'
OUT=ROOT/'assets/optimized'

def sha(data): return hashlib.sha256(data).hexdigest()
def dimensions(data): return struct.unpack('>II',data[16:24])

def optimize(f):
    source=ROOT/'assets'/f"{f['id']}.png"
    original=source.read_bytes(); w,h=dimensions(original)
    with tempfile.TemporaryDirectory() as td:
        dest=pathlib.Path(td)/'optimized.png'
        subprocess.run(['magick',str(source),'-filter','Lanczos','-resize','384x96>','-strip','-depth','8','-define','png:compression-level=9',str(dest)],check=True,capture_output=True)
        data=dest.read_bytes()
        if w<=384 and h<=96:
            # Only replace small originals if every decoded pixel is unchanged.
            cmp=subprocess.run(['magick','compare','-metric','AE',str(source),str(dest),'null:'],capture_output=True)
            if cmp.returncode or len(data)>=len(original): data=original
    digest=sha(data); path=OUT/f"{f['id']}-{digest[:12]}.png"; path.write_bytes(data)
    entry={'path':str(path.relative_to(ROOT)),'sha256':digest,'sourcePath':str(source.relative_to(ROOT)),'sourceSha256':sha(original)}
    return f['id'],entry,len(original),len(data),dimensions(original)!=dimensions(data)

if __name__=='__main__':
    OUT.mkdir(parents=True,exist_ok=True); pack=json.loads(PACK.read_text()); fs=[f for f in pack['filters'] if f.get('imageURL')]; manifest={}; before=after=resized=0
    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
        for id,entry,b,a,r in pool.map(optimize,fs): manifest[id]=entry; before+=b; after+=a; resized+=r
    for f in fs: f['imageURL']=manifest[f['id']]['path']
    PACK.write_text(json.dumps(pack,indent=2,ensure_ascii=False)+'\n'); (ROOT/'assets-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    print(f'{len(fs)} images: {before} -> {after} bytes ({100*(1-after/before):.1f}% reduction); {resized} resized; sources retained.')
