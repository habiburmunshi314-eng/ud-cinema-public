import hashlib,re,os
from pathlib import Path
import torch,soundfile as sf,numpy as np
from transformers import AutoTokenizer
from parler_tts import ParlerTTSForConditionalGeneration
style='Aman speaks expressively with a youthful Indian male voice, a slightly low pitch and a very natural, relaxed pace. The first line is soft and thoughtful, then his curiosity builds. Very clear close microphone studio sound, no background noise.'
def chunks(t):
    for s in re.split(r'(?<=[।!?])\s+|\n+',t.strip()):
        words=s.split()
        while words:
            n=min(27,len(words))
            if len(words)>27:
                n=next((j for j in range(27,10,-1) if words[j-1].endswith(',')),22)
            yield ' '.join(words[:n])
            words=words[n:]
def main():
    model='ai4bharat/indic-parler-tts'
    m=ParlerTTSForConditionalGeneration.from_pretrained(model).to('cuda').eval()
    tok=AutoTokenizer.from_pretrained(model)
    desc=AutoTokenizer.from_pretrained(m.config.text_encoder._name_or_path)(style,return_tensors='pt').to('cuda')
    sr=m.config.sampling_rate
    files=[]
    for i,line in enumerate(chunks(Path('draft.txt').read_text())):
        file=Path(hashlib.sha256((style+line).encode()).hexdigest()+'.wav')
        if not file.exists():
            prompt=tok(line,return_tensors='pt').to('cuda')
            torch.manual_seed(127)
            with torch.inference_mode():
                a=m.generate(input_ids=desc.input_ids,attention_mask=desc.attention_mask,prompt_input_ids=prompt.input_ids,prompt_attention_mask=prompt.attention_mask,max_new_tokens=1400)
            x=a.float().cpu().numpy().squeeze()
            if not np.isfinite(x).all() or np.max(abs(x))<0.003 or len(x)<sr*0.2: raise ValueError('Invalid narration chunk')
            sf.write(file,x,sr)
        files.append(file)
        print('Voice segment',i+1,flush=True)
    with sf.SoundFile('voice.wav','w',samplerate=sr,channels=1) as out:
        for f in files:
            out.write(sf.read(f,dtype='float32')[0])
            out.write(np.zeros(int(sr*.24)))
if __name__=='__main__': main()
