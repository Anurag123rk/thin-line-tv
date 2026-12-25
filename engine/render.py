import subprocess,sys,ep,scenes,math,os
from multiprocessing import Pool
import cv2; 
def job(a):
    cv2.setNumThreads(1); i,n,f0,f1=a; o=f'out/{i:02d}_{n}.mp4'; tmp=f'out/tmp_{n}.mp4'
    p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 30 -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -crf 18 -preset veryfast -threads 1 -colorspace bt709 -color_primaries bt709 -color_trc bt709 {tmp}'.split(),stdin=subprocess.PIPE)
    for f in range(f0,f1): p.stdin.write(scenes.frame(f/30).tobytes())
    p.stdin.close(); assert p.wait()==0; os.rename(tmp,o); return o
if __name__=='__main__':
    J=[(i,n,math.ceil(a*30-1e-6),math.ceil(b*30-1e-6)) for i,(n,a,b) in enumerate(ep.SC)]
    if len(sys.argv)>1: J=[j for j in J if j[1] in sys.argv[1:]]
    with Pool(2) as p: print(p.map(job,sorted(J,key=lambda j:j[2]-j[3]),chunksize=1))
