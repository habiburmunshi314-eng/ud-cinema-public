# UNKNOWN DETECTIVE · Light travel time

Mobile test: Actions → Render sky documentary test → Run workflow → 600 or 38 seconds → download sky-test after completion. Public, manual, silent astronomy test only. No API keys, no voice uploads, no background music. The separate smoke workflow checks an older particle preview.

## Offline visual pipeline
Use Python 3.12, Node 22, FFmpeg with libx264, ffprobe and installed fonts. Run from the repository root.

    npm install --ignore-scripts
    python run.py --demo

Output is work/demo/movie.mp4 (720p15). Add --hd for experimental 1080p30. The demo feeds the 38 public English sky labels into the pipeline. It illustrates light propagation with projected 3D particles, animated diagrams and shaded discs. It is not a photorealistic reconstruction. Fonts can vary by system.

For a private episode use a clean local checkout, put one narration line per shot in work/episode/script.txt and supply a matching work/episode/shots.tsv using sky.tsv as a template (mode|title|label). Use trusted input only. This pack supports astronomy only. Each shot gets equal time. Keep labels short. Prepare a matching timed audio file privately, then run

    python run.py --seconds 600 --audio work/episode/voice.wav

Without --audio the video is silent. Review estimated.hi.srt manually before use. Estimated captions are not speech recognition. Never commit private data, drafts, voice or secrets. Public workflow artifacts can be accessed by others.

## Optional private GPU experiments
Start.ipynb is a separate Kaggle draft and voice experiment (Qwen3-4B, Indic Parler Aman, no Gemini). Requires GPU, internet, model access and HF_TOKEN in notebook Secrets. Keep it private. Its short visual preview is independent of run.py. Long narration, runtime compatibility, voice rights and quota are unverified. Align speech to shots before muxing. No automatic fact check or publishing.

## Integrated upstream modules
Selected MIT components, with notices under each vendor directory. This integrates modules rather than running three independent full applications.

- [InfoFilm](https://github.com/fltman/infofilm/tree/da1dd5c04bc9a262d48aed619b3b0a1dbfaf768b) parses the scene document and estimates word times.
- [Brief2MP4](https://github.com/qualixar/brief2mp4/tree/3e216bce55b66fa275cef4d116698bd05d1a6efe) builds storyboard beats and caption cues. The adapter retimes beats.
- [OpenVideoHarness](https://github.com/ZLHad/OpenVideoHarness/tree/7426d026dafad8bd792bb8140d186722520ffd8c) canvas-film runtime draws the new sky.js scenes via Skia. Template language and fonts adjusted. No upstream demo episode included.

Upstream licenses cover their code. Check terms for any added voices and media separately.
