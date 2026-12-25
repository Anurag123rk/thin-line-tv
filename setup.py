# python setup.py : packages, fonts, voice model. Works on Windows, Mac and Linux. Safe to run twice.
import subprocess as sp,sys,os,shutil,glob,hashlib,urllib.request
R=os.path.dirname(os.path.abspath(__file__)); os.chdir(R)
def pip(*a):
    c=[sys.executable,'-m','pip','install','-q',*a]
    return sp.run(c).returncode==0 or sp.run(c+['--break-system-packages']).returncode==0
# versions of the voice packages are fixed so the anchors always sound the same
assert pip('pycairo' if os.name=='nt' else 'cairocffi','numpy','scipy','opencv-python-headless','soundfile','imageio-ffmpeg','kokoro-onnx==0.6.1','faster-whisper==1.2.1'),'package install failed'
if os.name!='nt': # Windows loads fonts/ privately from kit.py, nothing to install
    f=os.path.expanduser('~/Library/Fonts' if sys.platform=='darwin' else '~/.fonts'); os.makedirs(f,exist_ok=True); [shutil.copy(x,f) for x in glob.glob('fonts/*.ttf')]
    if shutil.which('fc-cache'): sp.run(['fc-cache','-f'])
if not shutil.which('ffmpeg'):
    import imageio_ffmpeg; os.makedirs('bin',exist_ok=True); t='bin/ffmpeg'+('.exe' if os.name=='nt' else ''); shutil.copy(imageio_ffmpeg.get_ffmpeg_exe(),t); os.chmod(t,0o755)
os.makedirs('models',exist_ok=True); U='https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/'
for n,h in(('kokoro-v1.0.onnx','7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5'),('voices-v1.0.bin','bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d')):
    p='models/'+n
    if not os.path.exists(p): print('downloading',n); urllib.request.urlretrieve(U+n,p+'.part'); os.replace(p+'.part',p)
    s=hashlib.sha256()
    with open(p,'rb') as q:
        for b in iter(lambda:q.read(1<<20),b''): s.update(b)
    if s.hexdigest()!=h: os.remove(p); sys.exit(n+' is not the exact voice file this show uses. Deleted it: run setup.py again.')
print('setup ok')
