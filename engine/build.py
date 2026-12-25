"""python build.py         -> renders the episode using the voices already in vo/
   python build.py --voice -> re-records voices from vo.py and re-times captions first"""
import subprocess as sp,sys,os,glob
_R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')); os.environ['PATH']=os.path.join(_R,'bin')+os.pathsep+os.environ['PATH']
def run(*a): print('>',*a); sp.run(a,check=True)
if __name__=='__main__':
    os.makedirs('out',exist_ok=True); py=sys.executable
    for f in glob.glob('out/*.mp4'): os.remove(f)
    if '--voice' in sys.argv:
        if os.path.exists('vo/words.json'): os.remove('vo/words.json')
        run(py,'vo.py'); run(py,'align.py')
    run(py,'audio.py'); run(py,'render.py')
    open('list.txt','w').write(''.join(f"file '{f.replace(os.sep,'/')}'\n" for f in sorted(glob.glob('out/[0-9]*.mp4'))))
    run('ffmpeg','-v','error','-y','-f','concat','-i','list.txt','-c','copy','v.mp4')
    run('ffmpeg','-v','error','-y','-i','mix_raw.wav','-af','loudnorm=I=-14.5:TP=-3:LRA=9,aresample=192000,alimiter=limit=0.74:attack=2:release=60:level=0','-ar','48000','mix.wav')
    run('ffmpeg','-v','error','-y','-i','v.mp4','-i','mix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart','episode.mp4')
    print('done: episode.mp4')
