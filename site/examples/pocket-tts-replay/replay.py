"""CPU-only, official preset, authored text; no audio cloning or inherited credentials."""
import argparse,json,os,pathlib,subprocess,sys,time
p=argparse.ArgumentParser()
p.add_argument('--out',required=True,type=pathlib.Path)
p.add_argument('--worker',action='store_true',help=argparse.SUPPRESS)
a=p.parse_args()
out=a.out.resolve()
if not a.worker:
    if out.exists() and any(out.iterdir()):raise SystemExit('output must be new or empty')
    out.mkdir(parents=True,exist_ok=True)
    for n in ['home','tmp','hf','audio']:(out/n).mkdir()
    env={'PATH':'/usr/bin:/bin','HOME':str(out/'home'),'TMPDIR':str(out/'tmp'),
         'HF_HOME':str(out/'hf'),'HF_HUB_DISABLE_IMPLICIT_TOKEN':'1','HF_HUB_DISABLE_TELEMETRY':'1',
         'DO_NOT_TRACK':'1','OMP_NUM_THREADS':'2','MKL_NUM_THREADS':'2','PYTHONUNBUFFERED':'1'}
    if os.environ.get('NODE_EXTRA_CA_CERTS'):env['NODE_EXTRA_CA_CERTS']=os.environ['NODE_EXTRA_CA_CERTS']
    with (out/'stdout.txt').open('w') as stdout,(out/'stderr.txt').open('w') as stderr:
        result=subprocess.run([sys.executable,'-I',str(pathlib.Path(__file__).resolve()),'--worker','--out',str(out)],cwd=out,env=env,stdout=stdout,stderr=stderr)
    print('worker exit',result.returncode,'logs in',out)
    raise SystemExit(result.returncode)
import hashlib,importlib.metadata,platform,threading,wave
import numpy as np
import torch
import pocket_tts
from pocket_tts import TTSModel
from pocket_tts.models.text_chunking import split_into_best_sentences
torch.set_num_threads(2)
torch.set_num_interop_threads(1)
t=time.perf_counter()
model=TTSModel.load_model(language='english')
load=time.perf_counter()-t
assert model.device.type=='cpu'
t=time.perf_counter()
state=model.get_state_for_audio_prompt('alba')
voice_time=time.perf_counter()-t
result={'versions':{n:importlib.metadata.version(n) for n in ['pocket-tts','torch','numpy','huggingface-hub','tokenizers','scipy']},
        'python':platform.python_version(),'platform':platform.system()+' '+platform.machine(),
        'device':str(model.device),'intraop_threads':torch.get_num_threads(),'interop_threads':torch.get_num_interop_threads(),
        'language':'english','voice':'alba','custom_audio_used':False,'sample_rate':model.sample_rate,
        'model_load_seconds':load,'voice_prepare_seconds':voice_time,'has_voice_cloning':model.has_voice_cloning,
        'parameter_count':sum(x.numel() for x in model.parameters()),
        'cases':[],'failures':[]}
(out/'checkpoint.json').write_text(json.dumps(result,indent=2))
cases=[
 ('short_first','The library opens at nine.'),
 ('short_repeat','The library opens at nine.'),
 ('punctuated','Wait, Nora! Is the lamp on? Yes; the green lamp is on.'),
 ('unpunctuated','wait nora is the lamp on yes the green lamp is on'),
 ('numbers','Dr. Reed paid 3.14 dollars for twelve cards.'),
 ('long','The little library has a quiet room beside the garden. Nora places twelve green cards on the table and checks the reading lamp. The first card describes a small bridge. The second card describes a wooden boat. Visitors may choose one card and write a short story. At nine, the librarian opens the door and welcomes the morning group. No one needs an account or a phone. Each visitor can read the instructions, try the lamp, and leave a note about the room. Before the group leaves, Nora counts the cards again. All twelve cards are still on the table. The library closes the room at noon and saves the stories for another day.'),
 ('korean_on_english','도서관은 아홉 시에 열립니다. 초록색 카드는 열두 장입니다.'),
]
for name,text in cases:
    torch.manual_seed(42)
    stop=threading.Event()
    timer=threading.Timer(30,stop.set)
    chunks=[]
    arrivals=[]
    row={'case':name,'text':text,'seed':42,'char_count':len(text)}
    row['text_chunks']=split_into_best_sentences(model.flow_lm.conditioner.tokenizer,text,50,model.pad_with_spaces_for_short_inputs,
       remove_semicolons=model.remove_semicolons,append_terminal_punctuation=model.append_terminal_punctuation,
       capitalize_first_letter=model.capitalize_first_letter,replace_characters=model.replace_characters)
    timer.start()
    t=time.perf_counter()
    try:
        for chunk in model.generate_audio_stream(state,text,copy_state=True,stop=stop):
            arrivals.append(time.perf_counter()-t)
            chunks.append(chunk.detach().cpu().float().flatten())
        row['total_seconds']=time.perf_counter()-t
        row['first_pcm_seconds']=arrivals[0] if arrivals else None
        row['chunk_count']=len(chunks)
        row['first_chunk_samples']=len(chunks[0]) if chunks else 0
        row['arrivals_seconds']=arrivals
        row['deadline_stopped']=stop.is_set()
        audio=torch.cat(chunks).numpy() if chunks else np.array([],dtype=np.float32)
        row['samples']=len(audio)
        row['audio_seconds']=len(audio)/model.sample_rate
        row['rtf']=row['total_seconds']/row['audio_seconds'] if len(audio) else None
        row['finite']=bool(np.isfinite(audio).all())
        row['peak']=float(np.abs(audio).max()) if len(audio) else 0
        row['rms']=float(np.sqrt(np.mean(audio**2))) if len(audio) else 0
        clipped=np.clip(audio,-1,1)
        row['clipped_samples']=int((np.abs(audio)>1).sum())
        pcm=(clipped*32767).astype('<i2')
        f=out/'audio'/(name+'.wav')
        with wave.open(str(f),'wb') as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(model.sample_rate)
            w.writeframes(pcm.tobytes())
        row['wav_sha256']=hashlib.sha256(f.read_bytes()).hexdigest()
    except Exception as e:row['error']=type(e).__name__+': '+str(e)
    finally:timer.cancel()
    result['cases'].append(row)
    (out/'result.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(name,json.dumps({k:v for k,v in row.items() if k not in ['text','text_chunks','arrivals_seconds']},ensure_ascii=False),flush=True)
for name,fn in [('empty_text',lambda:list(model.generate_audio_stream(state,''))),
                ('unsupported_korean_model',lambda:TTSModel.load_model(language='korean'))]:
    try:
        value=fn()
        result['failures'].append({'case':name,'unexpected_success':True})
    except Exception as e:result['failures'].append({'case':name,'error_type':type(e).__name__,'message':str(e).replace(str(out),'$RUN').replace(str(pathlib.Path(pocket_tts.__file__).resolve().parent.parent),'$SOURCE')})
result['artifacts']=[{'relative':str(f.relative_to(out)),'bytes':f.stat().st_size,'sha256':hashlib.sha256(f.read_bytes()).hexdigest()} for f in (out/'hf').rglob('*') if f.is_file() and not f.is_symlink() and '/blobs/' in str(f)]
(out/'result.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
