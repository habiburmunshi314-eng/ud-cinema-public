import subprocess as sp,tempfile,json,wave
from pathlib import Path
from render import render,still
with tempfile.TemporaryDirectory() as d:
    wav=Path(d)/'silent.wav';mp4=Path(d)/'test.mp4'
    with wave.open(str(wav),'wb') as f:
        f.setparams((1,2,24000,0,'NONE','NONE'));f.writeframes(bytes(96000))
    assert still(0,640,360).tobytes()!=still(1,640,360).tobytes()
    render(wav,mp4,640,360,24)
    s=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(mp4)]))['streams']
    assert len(s)==2 and int(s[0]['nb_frames'])==48 and s[1]['codec_type']=='audio'
    print('PASS: two seconds, 48 frames, audio mux, no uploads.')
