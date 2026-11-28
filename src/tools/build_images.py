"""Compress every manifest image (and render previews of PDF maps) for the web."""
import csv, os, subprocess, json
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
R='/workspace/headsville-research/'
OUT='/workspace/headsville-site/site/img/'
rows=list(csv.DictReader(open(R+'manifest.csv')))
def limit(t,f):
    if f.startswith('maps/tslac_map') or 'loc_glo_robertson_co_1889_50pct' in f: return 4200,72
    if t=='newspaper': return 2800,72
    if t in('map','aerial','patent','document'): return 2600,78
    return 1600,80
info={}
for x in rows:
    f=x['file']; t=x['type']
    base=os.path.splitext(os.path.basename(f))[0]
    src=R+f
    if f.endswith('.pdf'):
        tmp='/tmp/pdfprev_'+base
        if not os.path.exists(tmp+'.png'):
            subprocess.run(['pdftoppm','-png','-singlefile','-scale-to','3200',src,tmp],check=True)
        src=tmp+'.png'
    im=Image.open(src)
    if im.mode in('RGBA','LA','P'):
        im=im.convert('RGBA'); bg=Image.new('RGB',im.size,(255,255,255)); bg.paste(im,mask=im.split()[-1]); im=bg
    else: im=im.convert('RGB')
    mx,q=limit(t,f)
    full=im.copy(); full.thumbnail((mx,mx),Image.LANCZOS)
    full.save(OUT+'full/'+base+'.jpg',quality=q,optimize=True,progressive=True)
    th=im.copy(); th.thumbnail((560,560),Image.LANCZOS)
    th.save(OUT+'thumb/'+base+'.jpg',quality=70,optimize=True,progressive=True)
    info[f]={'name':base+'.jpg','w':full.size[0],'h':full.size[1],'tw':th.size[0],'th':th.size[1]}
json.dump(info,open('/workspace/headsville-site/src/image_info.json','w'),indent=1)
print(len(info))
