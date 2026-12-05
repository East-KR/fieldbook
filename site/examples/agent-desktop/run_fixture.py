"""Owned AppKit fixture: read-only by default; --click opts into one synthetic click."""
import argparse,json,os,pathlib,subprocess,time
p=argparse.ArgumentParser()
p.add_argument('--cli',required=True,help='agent-desktop 1.4.0 native executable')
p.add_argument('--out',required=True,help='new empty directory for all generated files')
p.add_argument('--click',action='store_true')
a=p.parse_args();cli=pathlib.Path(a.cli).resolve();out=pathlib.Path(a.out).resolve()
if out.exists() and any(out.iterdir()):raise SystemExit('--out must be new or empty')
out.mkdir(parents=True,exist_ok=True)
for d in ['home','tmp','logs']:(out/d).mkdir()
src=pathlib.Path(__file__).resolve().parent
env={'PATH':os.environ.get('PATH','/usr/bin:/bin'),'HOME':str(out/'home'),'TMPDIR':str(out/'tmp')}
for source,binary,frameworks in [('FieldbookNative.m','FieldbookNative',['AppKit']),('AXProbe.m','AXProbe',['Foundation','ApplicationServices'])]:
    cmd=['clang','-fobjc-arc']
    for f in frameworks:cmd+=['-framework',f]
    subprocess.run(cmd+[str(src/source),'-o',str(out/binary)],check=True,env=env,capture_output=True)
def command(name,args):
    r=subprocess.run(args,env=env,capture_output=True,text=True,timeout=15)
    (out/'logs'/name).write_text(r.stdout+r.stderr)
    print(name,r.stdout.strip())
    return r
log=(out/'logs/app.txt').open('w')
app=subprocess.Popen([str(out/'FieldbookNative'),str(out/'saved.json')],env=env,stdout=log,stderr=subprocess.STDOUT)
try:
    deadline=time.monotonic()+3
    while 'READY' not in (out/'logs/app.txt').read_text():
        if app.poll() is not None or time.monotonic()>deadline:raise RuntimeError('fixture did not become ready')
        time.sleep(.05)
    command('direct-ax.json',[str(out/'AXProbe'),str(app.pid)])
    windows=json.loads(command('windows.json',[str(cli),'list-windows','--app','FieldbookNative']).stdout)
    owned=[w for w in windows.get('data',[]) if w.get('pid')==app.pid]
    if len(owned)!=1:raise RuntimeError('expected one owned window; no snapshot or click sent')
    snap=json.loads(command('snapshot.json',[str(cli),'snapshot','--app','FieldbookNative','--window-id',owned[0]['id']]).stdout)
    if not snap.get('ok'):
        print('NO CLICK: snapshot failed; saved.json exists:',(out/'saved.json').exists())
    elif a.click:
        def walk(x):
            if isinstance(x,dict):
                yield x
                for v in x.values():yield from walk(v)
            elif isinstance(x,list):
                for v in x:yield from walk(v)
        buttons=[x for x in walk(snap['data']['tree']) if x.get('role')=='button' and x.get('name')=='Save fixture' and x.get('ref_id')]
        if len(buttons)!=1:raise RuntimeError('ambiguous save control; no click sent')
        command('click.json',[str(cli),'click',buttons[0]['ref_id']])
        command('after.json',[str(cli),'snapshot','--app','FieldbookNative','--window-id',owned[0]['id']])
        saved=json.loads((out/'saved.json').read_text())
        assert saved=={'count':1,'draft':'synthetic draft'},saved
        print('INDEPENDENT SAVE CHECK:',saved)
finally:
    app.terminate()
    try:app.wait(timeout=3)
    except subprocess.TimeoutExpired:app.kill();app.wait()
    log.close()
