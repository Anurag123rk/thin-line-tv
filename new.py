# python3 new.py my-story [ufo|ev|mistletoe] : new episode folder, starting from an example
import shutil,sys,os,glob
R=os.path.dirname(os.path.abspath(__file__)); d=os.path.join(R,'episodes',sys.argv[1]); os.makedirs(d+'/vo'); os.makedirs(d+'/out')
for f in glob.glob(R+'/engine/*.py')+glob.glob(R+'/examples/'+(sys.argv[2] if len(sys.argv)>2 else 'ufo')+'/*.py'): shutil.copy(f,d)
shutil.copy(R+'/check.py',d); print(d)
