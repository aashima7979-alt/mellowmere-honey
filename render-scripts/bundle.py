# Packs each scroll film's frames into two script files (rough pass first, then the rest) and builds dist/
import base64,glob,json,os,shutil
S='./site/';D='./dist/'
os.makedirs(D+'media',exist_ok=True); os.makedirs(D+'fonts',exist_ok=True)
for f in ('index.html','style.css','app.js'): shutil.copy(S+f,D+f)
for f in glob.glob(S+'fonts/*'): shutil.copy(f,D+'fonts/')
for f in glob.glob(S+'media/*.*'): shutil.copy(f,D+'media/')
shutil.copy(S+'media/hive/000.webp',D+'media/hive.webp')
for n in ('hive','comb','jar'):
    fr=sorted(glob.glob(f'{S}media/{n}/*.webp')); N=len(fr)
    for part,ix in (('a',[i for i in range(N) if i%4==0 or i==N-1]),('b',[i for i in range(N) if i%4 and i!=N-1])):
        with open(f'{D}media/{n}-{part}.js','w') as o:
            o.write(f'addFrames("{n}",[\n'+',\n'.join(f'[{i},"{base64.b64encode(open(fr[i],"rb").read()).decode()}"]' for i in ix)+'\n]);\n')
