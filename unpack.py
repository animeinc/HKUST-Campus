"""© 2026 @animeinc · CWB-049 · see LICENSE.txt and NOTICE.txt."""
import argparse, gzip, hashlib, json, struct
from pathlib import Path

root = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description='Reconstruct the v0.49 glTF binary for non-commercial projects.')
parser.add_argument('output', nargs='?', type=Path, default=root.parent/'CWB-049.glb')
dest = parser.parse_args().output.resolve()
if dest.suffix.lower() != '.glb' or root in dest.parents:
    parser.error('Write a new .glb outside this release folder.')
manifest = {line.split('  ',1)[1]:line[:64] for line in (root/'SHA256SUMS').read_text('utf-8').splitlines()}
parts = sorted(k for k in manifest if k.startswith('map-'))
if parts != ['map-%02d.dat'%i for i in range(36)]:
    raise ValueError('Incomplete model manifest')
with dest.open('xb') as out:
    try:
        for i, name in enumerate(parts):
            block = (root/name).read_bytes()
            if hashlib.sha256(block).hexdigest() != manifest[name]:
                raise ValueError('Checksum mismatch - '+name)
            raw = gzip.decompress(block)
            if i == 0:
                magic, version, length, size, tag = struct.unpack_from('<4sIII4s',raw)
                if (magic, version, tag) != (b'glTF',2,b'JSON') or '@animeinc' not in json.loads(raw[20:20+size])['asset']['copyright']:
                    raise ValueError('Unexpected model metadata')
            out.write(raw)
        if out.tell() != length:
            raise ValueError('Unexpected GLB size')
        out.flush()
    except BaseException:
        out.close()
        dest.unlink()
        raise
print('Verified GLB', dest, length, 'bytes. See LICENSE.txt and NOTICE.txt before sharing.')
