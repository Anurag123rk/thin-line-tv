# python start.py : one command. Installs everything, then proves the voices and drawings match the original.
import subprocess as sp,sys,os
R=os.path.dirname(os.path.abspath(__file__))
if not (3,10)<=sys.version_info[:2]<=(3,14): sys.exit('Use Python 3.10 to 3.14.')
os.makedirs(os.path.join(R,'output'),exist_ok=True)
for f in('setup.py','verify.py'):
    if sp.run([sys.executable,f],cwd=R).returncode: sys.exit(f+' stopped. Read the lines above, fix the setup only, and run start.py again.')
print('\nREADY. Next: follow DAILY.md to make videos.')
