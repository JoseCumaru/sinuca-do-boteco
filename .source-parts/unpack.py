from pathlib import Path
import base64,gzip,hashlib
meta = {'index.html': {'sha256': '59186f6570185d728edc4b47a99ef4f6a32769bfc37a57073ee29a0077e27db3', 'count': 9}, 'room.js': {'sha256': '14d6e51fe308697da6791de583fa84415d7d33f6b5a75a17b3e3bd7d1e0c3f80', 'count': 3}}
for name, info in meta.items():
    data=''.join((Path('.source-parts') / f'{name}.{i:02d}').read_text() for i in range(info['count']))
    raw=gzip.decompress(base64.b64decode(data))
    if hashlib.sha256(raw).hexdigest() != info['sha256']:
        raise SystemExit('Erro de integridade: ' + name)
    Path(name).write_bytes(raw)
