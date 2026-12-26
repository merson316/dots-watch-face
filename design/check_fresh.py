"""Runs the generator in a temporary copy and compares: are the XML, strings and images in the project what wff.py makes now?
Images are compared by their pixels, so another version of a library raises no false alarm."""
import os,shutil,subprocess,sys,tempfile
from PIL import Image,ImageChops
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));RES='watchface/src/main/res'
def same(a,b):
    if open(a,'rb').read()==open(b,'rb').read(): return True
    if not a.endswith('.png'): return False
    x,y=(Image.open(f).convert('RGBA') for f in(a,b));return x.size==y.size and max(e[1] for e in ImageChops.difference(x,y).getextrema())<=2
def files(r): return {os.path.relpath(os.path.join(d,f),r) for d,_,fs in os.walk(r) for f in fs}
with tempfile.TemporaryDirectory() as t:
    shutil.copytree(f'{ROOT}/design',f'{t}/design',ignore=shutil.ignore_patterns('__pycache__'));shutil.copytree(f'{ROOT}/{RES}',f'{t}/{RES}')
    subprocess.run([sys.executable,f'{t}/design/wff.py'],check=True,stdout=subprocess.DEVNULL)
    a,b=files(f'{ROOT}/{RES}'),files(f'{t}/{RES}');bad=sorted(a^b)+sorted(f for f in a&b if not same(f'{ROOT}/{RES}/{f}',f'{t}/{RES}/{f}'))
if bad: sys.exit(f'Not up to date, run design/wff.py: {", ".join(bad[:8])}{" ..." if len(bad)>8 else ""}')
print('The generated files are up to date.')
