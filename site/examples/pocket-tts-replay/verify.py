import hashlib,json,pathlib,wave
r=pathlib.Path(__file__).resolve().parent
d=json.loads((r/'result.json').read_text())
assert d['device']=='cpu' and d['sample_rate']==24000 and not d['custom_audio_used']
assert not d['has_voice_cloning']
assert len(d['cases'])==7
for c in d['cases']:
    assert 'error' not in c and not c['deadline_stopped']
    assert c['finite'] and c['rms']>0 and c['clipped_samples']==0
    assert 0<c['first_pcm_seconds']<=c['total_seconds']
    f=r/'audio'/(c['case']+'.wav')
    assert hashlib.sha256(f.read_bytes()).hexdigest()==c['wav_sha256']
    with wave.open(str(f)) as w:
        assert w.getframerate()==24000 and w.getnchannels()==1 and w.getsampwidth()==2
        assert w.getnframes()==c['samples']
fail={x['case']:x['error_type'] for x in d['failures']}
assert fail=={'empty_text':'ValueError','unsupported_korean_model':'FileNotFoundError'}
assert d['repeat_pcm16']['max_abs_difference_pcm_units']==1
print('PASS: seven real CPU WAVs, hashes/PCM shape/finite signal and observed errors')
print('Scope: no language intelligibility, ASR/WER, listener study or audible-latency score')
