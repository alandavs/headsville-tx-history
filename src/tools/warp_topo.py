"""Warp USGS 1966 GeoPDF topo quads (LGIDict georeferencing, Polyconic/NAD27)
into a single north-up lat/lon PNG overlay for Leaflet."""
import re, subprocess, sys, os
import numpy as np
from PIL import Image
from pyproj import Transformer
Image.MAX_IMAGE_PIXELS=None
M='/workspace/headsville-research/maps/'
QUADS=[('TX_Oletha_114837_1966_24000_geo.pdf'),('TX_Kosse_East_110072_1966_24000_geo.pdf')]
S=3.0  # render scale (216 dpi) -> ~2.8 m/px
BBOX=(31.250,-96.535,31.300,-96.440)  # S,W,N,E (1966 quads stop at 31.25 N)
OUTW=1700
def parse(f):
    b=open(M+f,'rb').read().decode('latin1')
    i=b.find('/LGIDict')
    seg=b[i:i+4000]
    nums=lambda s:[float(x) for x in re.findall(r'\(([-0-9.e]+)\)',s)]
    ctm=nums(re.search(r'/CTM\[(.*?)\]',seg).group(1))
    cm=float(re.search(r'CentralMeridian\(([-0-9.]+)\)',seg).group(1))
    nl=nums(re.search(r'/Neatline\[(.*?)\]',seg).group(1))
    w,h=[float(x) for x in re.search(r'/MediaBox\[0 0 ([0-9.]+) ([0-9.]+)\]',b).groups()]
    return ctm,cm,np.array(nl).reshape(-1,2),w,h
def render(f,tag):
    out=f'/tmp/{tag}'
    if not os.path.exists(out+'.png'):
        subprocess.run(['pdftoppm','-r',str(int(72*S)),'-png','-singlefile',M+f,out],check=True)
    return np.array(Image.open(out+'.png').convert('RGB'))
S_,W,N,E=BBOX
outh=int(round(OUTW*(N-S_)/((E-W)*np.cos(np.radians((N+S_)/2)))))
lon=np.linspace(W,E,OUTW); lat=np.linspace(N,S_,outh)
LON,LAT=np.meshgrid(lon,lat)
out=np.zeros((outh,OUTW,4),np.uint8)
from matplotlib.path import Path
for k,f in enumerate(QUADS):
    ctm,cm,nl,w,h=parse(f)
    img=render(f,f'q{k}')
    H,Wd=img.shape[:2]
    t=Transformer.from_crs('EPSG:4326',f'+proj=poly +lat_0=0 +lon_0={cm} +x_0=0 +y_0=0 +ellps=clrk66 +towgs84=-8,160,176,0,0,0,0 +units=m',always_xy=True)
    X,Y=t.transform(LON,LAT)
    a,b_,c,d,e,f_=ctm
    # x=a*px+c*py+e ; y=b*px+d*py+f
    det=a*d-b_*c
    px=( d*(X-e)-c*(Y-f_))/det
    py=(-b_*(X-e)+a*(Y-f_))/det
    inside=Path(nl).contains_points(np.c_[px.ravel(),py.ravel()]).reshape(px.shape)
    ix=np.round(px/w*Wd).astype(int); iy=np.round((h-py)/h*H).astype(int)
    ok=inside&(ix>=0)&(ix<Wd)&(iy>=0)&(iy<H)
    out[ok,:3]=img[iy[ok],ix[ok]]; out[ok,3]=255
    print(f,ok.mean())
dst=sys.argv[1]
Image.fromarray(out).save(dst,optimize=True)
print('bounds',[[S_,W],[N,E]], out.shape)
