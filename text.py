"""Generate a draft, never publish. Runtime data belongs in work/ only."""
import torch,sys,json,re
from pathlib import Path
from transformers import AutoModelForCausalLM,AutoTokenizer
def main():
    cfg=json.loads(Path('settings.json').read_text())
    model='Qwen/Qwen3-4B'
    tok=AutoTokenizer.from_pretrained(model)
    m=AutoModelForCausalLM.from_pretrained(model,torch_dtype=torch.float16,device_map={'':'cuda:0'})
    def ask(q,n):
        s=tok.apply_chat_template([dict(role='user',content=q)],tokenize=False,add_generation_prompt=True,enable_thinking=False)
        x=tok(s,return_tensors='pt').to('cuda')
        y=m.generate(**x,max_new_tokens=n,do_sample=False)
        return tok.decode(y[0,x.input_ids.shape[-1]:],skip_special_tokens=True).split('</think>')[-1].strip()
    topic=cfg['topic']
    count=cfg['minutes']
    brief=f'Documentary about {topic}. Evidence notes: {cfg["notes"]}. Distinguish hypotheses from facts. Never invent quotes or sources.'
    outline=ask(brief+f' Give {count} distinct numbered chapter titles in narrative order, in English.',450)
    Path('outline.txt').write_text(outline)
    chapters=[]
    for i in range(count):
        q=brief+' Outline: '+outline+f'\nWrite ONLY chapter {i+1} of {count}. Spoken natural Hindi in Devanagari. About 135 words in 10 short sentences. No titles, stage directions, numbering or markdown. Write numbers in words. Do not repeat the intro.'
        t=ask(q,850)
        if re.search('[\u3400-\u9fff]',t) or len(re.findall('[\u0900-\u097f]',t))<60:
            raise ValueError('Unexpected script language. Inspect draft.')
        chapters.append(t)
        Path('draft.txt').write_text('\n\n'.join(chapters))
if __name__=='__main__': main()
