"""Original 3D particle camera for space-only renderer checks. No external assets."""
import numpy as np,subprocess as sp,wave,math
from PIL import Image,ImageDraw
def still(t,w,h):
    rng=np.random.default_rng(42)
    n=12000
    r=rng.uniform(.05,2,n)
    a=r*4.7+rng.integers(0,4,n)*math.pi/2+rng.normal(0,.21,n)+t*.052
    x,y,z=r*np.cos(a),rng.normal(0,.065,n),r*np.sin(a)
    pitch=.52+.29*math.sin(.19*t)
    depth=3.7+.4*math.cos(t*.15)+y*np.sin(pitch)+z*np.cos(pitch)
    u=(w*.5+h*1.35*x/depth).astype(int)
    v=(h*.5+h*1.35*(y*np.cos(pitch)-z*np.sin(pitch))/depth).astype(int)
    mask=(u>=0)&(v>=0)&(u<w)&(v<h)
    arr=np.zeros((h,w,3),'uint8');arr[:]=[4,9,23]
    arr[v[mask],u[mask]]=np.where((r[mask]<.49)[:,None],[255,207,145],[135,186,237])
    im=Image.fromarray(arr)
    d=ImageDraw.Draw(im)
    for i in range(350):
        xx,yy=rng.random(2)
        c=int(80+65*math.sin(i+t))
        d.point((xx*w,yy*h),fill=(c,c,c+60))
    return im
def render(audio,target,w=1280,h=720,fps=24):
    with wave.open(str(audio)) as f:seconds=f.getnframes()/f.getframerate()
    p=sp.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r',str(fps),'-i','-','-i',str(audio),'-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-movflags','+faststart',str(target)],stdin=sp.PIPE)
    for frame in range(math.ceil(seconds*fps)):p.stdin.write(still(frame/fps,w,h).tobytes())
    p.stdin.close()
    if p.wait(): raise RuntimeError('FFmpeg failed')
