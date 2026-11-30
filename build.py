#!/usr/bin/env python3
"""Build a portable Nuvio Fusion pack for any static HTTP(S) host."""
import argparse, copy, hashlib, json, pathlib, re, shutil, struct
from urllib.parse import urlsplit
ROOT = pathlib.Path(__file__).resolve().parent

def verify():
    pack = json.loads((ROOT / 'pack.json').read_text())
    manifest = json.loads((ROOT / 'assets-manifest.json').read_text())
    ids = [f['id'] for f in pack['filters']]
    assert len(ids) == len(set(ids)), 'Duplicate filter IDs'
    groups = {g['id'] for g in pack['groups']}
    assert len(groups) == len(pack['groups']), 'Duplicate group IDs'
    assert all(g['color'] == '#858283' for g in pack['groups'])
    for f in pack['filters']:
        assert f['groupId'] in groups and f['borderColor'] == '#858283'
        if f.get('imageURL'):
            entry = manifest[f['id']]
            path = ROOT / entry['path']
            assert f['imageURL'] == entry['path']
            data = path.read_bytes()
            assert data.startswith(b'\x89PNG\r\n\x1a\n')
            assert hashlib.sha256(data).hexdigest() == entry['sha256']
            if entry.get('sourcePath'):
                source = ROOT / entry['sourcePath']
                assert hashlib.sha256(source.read_bytes()).hexdigest() == entry['sourceSha256']
                w,h = struct.unpack('>II',data[16:24])
                assert w <= 384 and h <= 96
                assert entry['sha256'][:12] in path.name
    assert set(manifest) == {f['id'] for f in pack['filters'] if f.get('imageURL')}
    fs = {f['name']: f for f in pack['filters']}
    tests = {'[TEL+TAM+HIN]': {'TEL','TAM','HIN'}, 'Telugu.Subtitles': set(), 'Dolby Atmos': {'Atmos'}, 'E-AC-3 JOC 5.1': {'Atmos','5.1'}, 'TrueHD 7.1 Atmos': {'Atmos','7.1'}, 'EAC3 5.1': {'5.1'}, '5.0':set(), '8.1':set(), '7.0':set()}
    focus = {'TEL','TAM','HIN','Atmos','5.1','7.1'}
    for sample, expected in tests.items():
        actual = {n for n in focus if re.search(fs[n]['pattern'],sample)}
        assert actual == expected, (sample,actual,expected)
    print(f"Verified {len(ids)} filters, {len(groups)} groups, {len(manifest)} PNG assets, {len(tests)} regression cases.")
    return pack

def build(base):
    u = urlsplit(base)
    if u.scheme not in ('http','https') or not u.netloc or u.username or u.password or u.query or u.fragment:
        raise ValueError('Supply an HTTP(S) base URL without credentials, query or fragment')
    pack = copy.deepcopy(verify())
    out = ROOT / 'dist'; out.mkdir(exist_ok=True)
    shutil.copytree(ROOT / 'assets', out / 'assets', dirs_exist_ok=True)
    for f in pack['filters']:
        if f.get('imageURL'): f['imageURL'] = base.rstrip('/') + '/' + f['imageURL']
    (out / 'badges.json').write_text(json.dumps(pack,separators=(',',':'),ensure_ascii=False)+'\n')
    print('Import URL:',base.rstrip('/')+'/badges.json')

if __name__ == '__main__':
    p=argparse.ArgumentParser(); p.add_argument('--base-url'); p.add_argument('--verify',action='store_true'); args=p.parse_args()
    if args.base_url: build(args.base_url)
    else: verify()
