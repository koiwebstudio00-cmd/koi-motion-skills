"""Extrae la escena de referencia y verifica los recursos web."""
from pathlib import Path
import shutil, argparse, hashlib, json, urllib.request, zipfile
assets = Path(__file__).resolve().parents[1] / 'assets'
cli = argparse.ArgumentParser()
cli.add_argument('destino', type=Path)
cli.add_argument('--nogal', action='store_true', help='Comparar el acabado descartado')
cli.add_argument('--offline',action='store_true', help='Extraer solo escena y originales')
cli.add_argument('--medios',type=Path,help='Carpeta de respaldo local con visor, video y música')
args = cli.parse_args()
out = args.destino
def check(path, digest):
    if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError(f'Integridad incorrecta en {path}')
manifest = json.loads((assets/'recursos.json').read_text())
import io
archive = b''.join(part.read_bytes() for part in sorted(assets.glob('casa-rojas.part-*')))
if hashlib.sha256(archive).hexdigest()!=manifest['sha256']:
    raise ValueError('Faltan partes del proyecto o hay una descarga dañada')
out.mkdir(parents=True,exist_ok=False)
with zipfile.ZipFile(io.BytesIO(archive)) as z:
    z.extractall(out)
if not args.nogal:
    p = out/'maps.js'
    p.write_text("export {stone,stucco,marble} from './detail-maps.js'\n"+''.join(f'import wood{i} from "./assets/wood{i}.webp"\n' for i in range(3))+'export const wood=[wood0,wood1,wood2]\n'+p.read_text().split('\n',1)[1])
    p = out/'surfaces.js'
    p.write_text(p.read_text().replace('1.72,1.05,.78,0xe3bd99','1.38,.78,.56,0xe1c3ac').replace("if(id==='wood')uv.setXY(i,v/size,-u/size)\n else ","").replace('anisotropy=i?2:8',"anisotropy=id==='wood'?4:(i?2:8)"))
encoder=out/'web-film.sh'
encoder.write_text(encoder.read_text().replace('3600k','2630k'))
web=out/'web/assets'
web.mkdir()
def obtener(dst):
    if args.medios:
        shutil.copyfile(args.medios/dst.name,dst)
    else:
        urllib.request.urlretrieve(manifest['base']+dst.name,dst)
if not args.offline:
    for name,digest in manifest['web'].items():
        dst=web/name
        obtener(dst)
        check(dst,digest)
    if not args.nogal:
        dst=web/'film.mp4'
        obtener(dst)
        check(dst,manifest['film_sha256'])
print(out.resolve())
