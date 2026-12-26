"""Run from repository root. Public demo uses only the labels in sky.tsv."""
import argparse, shutil, subprocess as sp, math
from pathlib import Path
from integrate import prepare, ROOT

def render(folder, seconds, hd=False, audio=None):
    folder=folder.resolve()
    prepare(folder,seconds)
    import os
    size,rate,scale=('1920x1080',30,'1') if hd else ('1280x720',15,str(2/3))
    def frames(path):
        return int(sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=nb_frames','-of','csv=p=0',path]))
    playlist=folder/'parts.txt'
    with playlist.open('w') as parts, (folder/'canvas.log').open('w') as log:
        for i,start in enumerate(range(0,rate*seconds,300)):
            end=min(start+300,rate*seconds)
            clip=folder/f'v{i:03}.mp4'
            with sp.Popen(['node',ROOT/'offline.cjs',folder,str(start),str(end),str(rate)],stdout=sp.PIPE,stderr=log,env=dict(os.environ,SCALE=scale)) as proc:
                try:
                    sp.run(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','rgba','-s',size,'-r',str(rate),'-i','-','-preset','veryfast','-c:v','libx264','-pix_fmt','yuv420p','-crf','18',clip],stdin=proc.stdout,check=True)
                finally:
                    proc.stdout.close()
            if proc.returncode or frames(clip)!=end-start: raise RuntimeError('Incomplete segment, see canvas.log')
            print(end,'/',rate*seconds,flush=True)
            parts.write(f"file '{clip.name}'\n")
    out=folder/'movie.mp4'
    args=[]
    if audio:
        length=float(sp.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',audio]))
        if not math.isfinite(length) or abs(length-seconds)>.2: raise ValueError('Supply a pre-timed audio track matching film duration')
        args=['-i',audio,'-map','0:v','-map','1:a:0','-c:a','aac','-b:a','192k']
    sp.run(['ffmpeg','-v','error','-y','-f','concat','-safe','1','-i',playlist,*args,'-c:v','copy','-movflags','+faststart',out],check=True)
    if frames(out)!=seconds*rate: raise RuntimeError('Final video frame count mismatch')
    print(out)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--demo',action='store_true')
    p.add_argument('--hd',action='store_true')
    p.add_argument('--audio',type=Path)
    p.add_argument('--seconds',type=int,default=600)
    a=p.parse_args()
    folder=ROOT/'work'/('demo' if a.demo else 'episode')
    folder.mkdir(parents=True,exist_ok=True)
    if a.demo:
        labels=[x.split('|')[2] for x in (ROOT/'sky.tsv').read_text().splitlines()]
        (folder/'script.txt').write_text('\n'.join(labels))
    if a.seconds<38: p.error('At least 38 seconds required')
    render(folder,a.seconds,a.hd,a.audio)
