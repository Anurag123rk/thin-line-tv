# python verify.py : proves this computer draws and speaks exactly like the original show.
import os,sys,subprocess as sp,shutil
R=os.path.dirname(os.path.abspath(__file__)); d=os.path.join(R,'episodes','_verify')
if len(sys.argv)<2:
    shutil.rmtree(d,ignore_errors=True); sp.run([sys.executable,'new.py','_verify','ev'],cwd=R,check=True)
    print('recording the voices...'); sp.run([sys.executable,'vo.py'],cwd=d,check=True)
    shutil.move(d+'/vo',d+'/vo_new'); shutil.copytree(R+'/reference/vo',d+'/vo'); shutil.copy(__file__,d+'/v.py'); sys.exit(sp.run([sys.executable,'v.py','go'],cwd=d).returncode)
import json,numpy as np,cv2,soundfile as sf,scenes,ep
ok=True; ref=os.path.join(scenes.kit._R,'reference')
def spec(p):
    a,s=sf.read(p); a=a/np.sqrt((a**2).mean()); n=1024; w=np.hanning(n); return np.log1p(np.array([np.abs(np.fft.rfft(a[i:i+n]*w))[:300] for i in range(0,len(a)-n,512)])),len(a)/s
for k in ep.M:
    (a,x),(b,y)=spec(f'vo/{k}.wav'),spec(f'vo_new/{k}.wav'); n=min(len(a),len(b)); c=float(np.corrcoef(a[:n].ravel(),b[:n].ravel())[0,1]); g=abs(x-y)<.12 and c>.9; ok&=g
    print(f"voice {ep.WHO[k]:5} {k:6} match {c*100:5.1f}%  length {y:.2f}s vs {x:.2f}s  {'ok' if g else 'DIFFERENT'}")
for t in(1.2,2.9,5.2,13.2,17.3,25.3,29.6,33.6,40.0):
    im=cv2.resize(scenes.frame(t),(540,960),interpolation=cv2.INTER_AREA); f=f'{ref}/{t}.png'
    if len(sys.argv)>2: cv2.imwrite(f,im[...,::-1]); continue
    q=float(np.abs(im[...,::-1].astype(int)-cv2.imread(f).astype(int)).mean()); g=q<3; ok&=g; print(f"picture {t:5}s  difference {q:.2f}/255  {'ok' if g else 'DIFFERENT'}")
    if not g: cv2.imwrite(f'diff_{t}.png',np.hstack([cv2.imread(f),im[...,::-1]]))
print('\nVERIFIED: same voices, same pictures.' if ok else '\nNOT THE SAME. Do not make videos yet: report the lines marked DIFFERENT. For pictures, look at episodes/_verify/diff_*.png (left original, right this computer).'); sys.exit(not ok)
