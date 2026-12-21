import hashlib, json, xml.etree.ElementTree as ET
from pathlib import Path
root=Path(__file__).resolve().parents[1]
entries=json.loads((root/'manifest.json').read_text())['versions']
assert len(entries)==11 and len({e['version'] for e in entries})==11
for e in entries:
    p=root/e['path']; raw=p.read_bytes(); text=raw.decode('utf-8')
    assert hashlib.sha256(raw).hexdigest()==e['sha256']
    assert len(text)==e['characters']
    assert len(text.replace('\r\n','\n'))==e['lf_characters']
    ET.fromstring(text[text.index('<adaptive_thinking_protocol'):])
    if e['status']=='reconstructed':
        assert 'reconstructed' in p.parts and 'reconstruct' in text.splitlines()[0]
    print('PASS',e['version'],e['status'],e['characters'])
print('Archive checks passed; behavioral evaluation not run.')
