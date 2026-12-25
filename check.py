# In an episode folder.  python3 check.py stills [t1 t2 ...] : contact sheets of drawn frames BEFORE rendering (stills_1.png ...)
#                        python3 check.py final             : checks episode.mp4 (length, loudness, what the voices really say)
import sys,subprocess as sp
if sys.argv[1]=='stills':
    import scenes,ep,cv2,numpy as np
    ts=[float(x) for x in sys.argv[2:]]
    if not ts:
        ts=[1.2,2.9]
        for n,a,b in ep.SC[1:]: ts+=[a+.45]+[t for t in np.arange(a+1.5,b-.2,1.3)]
        ts+=[ep.END-.4]
    f=[]
    for t in ts:
        im=cv2.resize(scenes.frame(float(t)),(450,800),interpolation=cv2.INTER_AREA); cv2.putText(im,f'{t:.2f}s',(8,790),0,.8,(255,255,255),2); f.append(im)
    for k in range(0,len(f),8):
        g=f[k:k+8]; g+=[np.zeros_like(f[0])]*(8-len(g)); cv2.imwrite(f'stills_{k//8+1}.png',cv2.cvtColor(np.vstack([np.hstack(g[:4]),np.hstack(g[4:])]),cv2.COLOR_RGB2BGR))
    print(len(f),'frames ->',(len(f)+7)//8,'sheets')
else:
    import kit
    r=sp.run(['ffmpeg','-hide_banner','-i','episode.mp4','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True,encoding='utf-8',errors='replace').stderr.splitlines()
    print('\n'.join(l.strip() for l in [x for x in r if 'Duration' in x or 'Video: h264' in x][:2]+[x for x in r[-14:] if 'I:' in x or 'Peak:' in x]))
    import soundfile as sf; from scipy.signal import resample_poly; from faster_whisper import WhisperModel
    a,s=sf.read('mix.wav'); print(' '.join(x.text for x in WhisperModel('small.en',compute_type='int8').transcribe(resample_poly(a.mean(1),1,3).astype('f4'))[0]))
