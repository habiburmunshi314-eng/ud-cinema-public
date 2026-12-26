"""Build an offline film page, scene timing and caption sidecar in a private work directory."""
import sys,json,shutil,os,re,wave,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parent
def prepare(folder,seconds=600):
    folder=Path(folder).resolve()
    project=folder/'site'
    shutil.copytree(ROOT/'vendor/ovh',project,dirs_exist_ok=True)
    board=folder/'info'
    shutil.copytree(ROOT/'vendor/info',board,dirs_exist_ok=True)
    (board/'music').mkdir(exist_ok=True)
    (board/'music/cuts.json').write_text('{}')
    (board/'film.json').write_text('{"fps":30,"script":"episode.md","locale":"hi-IN"}')
    spec=(folder/'shots.tsv' if (folder/'shots.tsv').exists() else ROOT/'sky.tsv').read_text().strip().splitlines()
    lines=(folder/'script.txt').read_text().strip().splitlines()
    if len(spec)!=len(lines): raise ValueError('Provide an approved shot for every line in shots.tsv')
    doc='# Film\n'; plan=[]
    for i,(entry,line) in enumerate(zip(spec,lines)):
        mode,title,label=entry.split('|')
        if not line.strip() or re.search('[\u3400-\u9fff]',entry+line):raise ValueError('Empty line or unapproved text')
        doc+=f'## S{i+1:02d} · {mode}\n<!-- title: {title} -->\n{line}\n'
        plan.append(dict(mode=mode,label=label))
    (board/'episode.md').write_text(doc)
    sys.path[:0]=[str(board/'tools'),str(ROOT/'vendor/brief/scripts')]
    import build_timeline as info, film_script, film_storyboard,film_captions
    _,scenes=info.parse()
    assert len(scenes)==len(lines)
    script=folder/'brief.md'
    script.write_text('# Script\npace: 145\n\n'+''.join(f"## L{i+1:02d}\nsay: {s['text']}\nscreen: {s['title']}\nvisual: title\n\n" for i,s in enumerate(scenes)))
    src=film_script.read_script(script)
    sb=film_storyboard.build_storyboard(src,{'title':'Light travel time'},'astronomy documentary',fps=30)
    assert len(sb['beats'])==len(plan)
    timings={'lines':{}}
    fps=30
    for i,(scene,b,row) in enumerate(zip(scenes,sb['beats'],plan)):
        a=round(i*seconds*fps/len(plan))/fps
        end=round((i+1)*seconds*fps/len(plan))/fps
        lid=b['lines'][0]
        b.update(line_starts={lid:a+.2},duration=end-a,start=a)
        row.update(at=a,title=b['caption'],focus=b['camera']['fx'],act=b['act'])
        words,total=info.estimated_words(scene['text'])
        rate=(end-a-.5)/total
        timings['lines'][lid]={'words':[dict(text=w['w'],start=w['s']*rate,end=w['e']*rate) for w in words]}
    sb.update(duration=seconds,retimed=True)
    (folder/'storyboard.json').write_text(json.dumps(sb,indent=2))
    (folder/'estimated.hi.srt').write_text(film_captions.to_srt(film_captions.caption_cues(sb,timings)))
    config='const DATA='+json.dumps(plan)+'; const LENGTH='+str(float(seconds))+';\n'
    (project/'src/50-shots.js').write_text(config+(ROOT/'sky.js').read_text())
    return project
if __name__=='__main__':prepare(sys.argv[1],int(sys.argv[2]) if len(sys.argv)>2 else 600)
