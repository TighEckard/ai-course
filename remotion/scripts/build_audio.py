#!/usr/bin/env python3
"""Voice + SFX + mix for one or all specs in content/. Writes public/audio/<id>.wav and public/timing/<id>.json.
Kokoro (Apache-2.0, local ONNX), SFX CC0/MIT pack in public/sfx, final -15 LUFS. Then runs speech-to-text and reports word accuracy."""
import json, sys, re, os, subprocess, glob
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KDIR = os.environ.get('KOKORO_DIR', '/tmp/w/kok')
STT = os.environ.get('STT_DIR', '/tmp/w/kok/sherpa-onnx-whisper-base.en')
SR = 48000; KSR = 24000
os.makedirs(f'{ROOT}/public/audio', exist_ok=True); os.makedirs(f'{ROOT}/public/timing', exist_ok=True)
k = Kokoro(f'{KDIR}/kokoro-v1.0.onnx', f'{KDIR}/voices-v1.0.bin')
VO = {'N': (0.6 * k.get_voice_style('af_heart') + 0.4 * k.get_voice_style('af_bella'), 1.03),
      'M': (0.6 * k.get_voice_style('am_michael') + 0.4 * k.get_voice_style('am_adam'), 1.05),
      'S': (0.7 * k.get_voice_style('am_puck') + 0.3 * k.get_voice_style('am_michael'), 1.08)}

def dec(path):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True)
    return np.frombuffer(r.stdout, np.float32).copy()

t = np.arange(SR) / SR
def synth(kind):
    if kind == 'ding': return (np.sin(2*np.pi*1318*t) + .5*np.sin(2*np.pi*1975*t)) * np.exp(-t*6) * .35
    if kind == 'ring':
        tt = np.arange(int(SR*0.9))/SR
        return (np.sin(2*np.pi*440*tt)+np.sin(2*np.pi*480*tt))*(np.sin(2*np.pi*20*tt)>0)*.13
    if kind == 'shutter':
        n = np.random.RandomState(1).randn(int(SR*.12)) * np.exp(-np.arange(int(SR*.12))/SR*60)
        return np.concatenate([n, np.zeros(int(SR*.05)), n*.7]) * .5
    return dec(f'{ROOT}/public/sfx/{kind}.ogg') * 0.45

def build(spec_path):
    S = json.load(open(spec_path)); name = S['id']
    lead = S.get('lead', 0.15); gap = 0.2
    out = [np.zeros(int(KSR * lead), np.float32)]; tcur = lead; beats = []
    for b in S['beats']:
        style, sp = VO[b.get('v', S.get('voice', 'N'))]
        a, _ = k.create(b['say'], voice=style, speed=b.get('speed', sp), lang='en-us')
        a = a.astype(np.float32)
        nz = np.where(np.abs(a) > 0.01)[0]; a = a[max(0, nz[0]-400): nz[-1]+1200]
        d = len(a) / KSR
        words = b['say'].split()
        wts = [len(re.sub(r'[^\w$]', '', w)) + 2 + (5 if re.search(r'[.,?!:]$', w) else 0) for w in words]
        tot = sum(wts); acc = 0; wl = []
        for w, wt in zip(words, wts):
            wl.append({'w': w, 't': round(tcur + d*acc/tot, 3)}); acc += wt
        end = tcur + d + (0.9 if b['scene'] == 'cta' else b.get('pause', gap))
        if b['scene'] == 'chat':  # leave time for the typed question and answer to finish
            need = 8/30 + len(b['ui']['q'])/45 + 22/30 + len(b['ui']['a'])/70 + 0.7
            end = max(end, tcur + need)
        beats.append(dict(b, start=round(tcur, 3), end=round(end, 3), words=wl))
        out.append(a); out.append(np.zeros(int(KSR*(end-tcur-d)), np.float32)); tcur = end
    raw = f'/tmp/{name}_raw.wav'; sf.write(raw, np.concatenate(out), KSR)
    subprocess.run(['ffmpeg','-y','-v','error','-i',raw,'-af',
      'highpass=f=90,equalizer=f=250:t=q:w=1:g=-2,equalizer=f=3200:t=q:w=1.2:g=3,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,loudnorm=I=-16:TP=-1.5',
      '-ar',str(SR),f'/tmp/{name}_v.wav'],check=True)
    v = dec(f'/tmp/{name}_v.wav'); N = int((tcur + 0.3) * SR)
    mix = np.zeros(N, np.float32); mix[:len(v)] += v[:N]
    for b in beats:
        for kind, off in ([b['sfx']] if b.get('sfx') else []):
            s = synth(kind); i = max(0, int((b['start'] + off - 0.05) * SR)); mix[i:i+len(s)] += s[:N-i]
        for extra in b.get('sfx2', []):
            s = synth(extra[0]); i = max(0, int((b['start'] + extra[1]) * SR)); mix[i:i+len(s)] += s[:N-i]
        if b['start'] > 0.5 and b.get('sfx', ['x'])[0] != 'dash':
            w = dec(f'{ROOT}/public/sfx/dash.ogg') * 0.16; j = max(0, int((b['start']-0.12)*SR)); mix[j:j+len(w)] += w[:N-j]
    if S.get('music'):
        mp = f"{ROOT}/public/music/{S['music']}"
        if os.path.exists(mp):
            m = dec(mp)[int(S.get('music_start',0)*SR):][:N]; m = np.pad(m,(0,N-len(m)))
            env = np.convolve(np.pad(np.abs(v),(0,max(0,N-len(v))))[:N], np.ones(int(SR*.25))/(SR*.25), 'same')
            duck = np.convolve(np.where(env>0.02,0.14,0.38), np.ones(int(SR*.15))/(SR*.15), 'same')
            fade = np.ones(N); fl=int(SR*0.8); fade[-fl:] = np.linspace(1,0,fl); mix += m*duck*fade
    open(f'/tmp/{name}_mix.f32','wb').write(mix.astype(np.float32).tobytes())
    subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i',f'/tmp/{name}_mix.f32','-af','loudnorm=I=-15:TP=-1.2:LRA=9','-ar','48000','-ac','2',f'{ROOT}/public/audio/{name}.wav'],check=True)
    json.dump({'id':name,'dur':round(tcur,3),'beats':beats}, open(f'{ROOT}/public/timing/{name}.json','w'), indent=1)
    # STT check of the voice track
    import sherpa_onnx
    rec = sherpa_onnx.OfflineRecognizer.from_whisper(encoder=f'{STT}/base.en-encoder.int8.onnx', decoder=f'{STT}/base.en-decoder.int8.onnx', tokens=f'{STT}/base.en-tokens.txt', language='en', task='transcribe', num_threads=4)
    data, sr = sf.read(f'/tmp/{name}_v.wav', dtype='float32'); st = rec.create_stream(); st.accept_waveform(sr, data); rec.decode_stream(st)
    norm = lambda s: re.sub(r'[^a-z0-9 ]','',s.lower().replace('-',' ')).split()
    want = norm(' '.join(b['say'] for b in beats)); got = norm(st.result.text)
    import difflib; ratio = difflib.SequenceMatcher(None, want, got).ratio()
    print(f'{name}: {tcur:.1f}s  STT match {ratio:.0%}'); print('  heard:', st.result.text.strip()[:300])
    return ratio

if __name__ == '__main__':
    files = sys.argv[1:] or sorted(glob.glob(f'{ROOT}/content/*.json'))
    for f in files: build(f)
