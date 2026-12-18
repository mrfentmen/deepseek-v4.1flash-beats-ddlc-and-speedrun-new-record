import json, os, subprocess, time, urllib.request, shutil, sys

MCP='http://127.0.0.1:8788/mcp'
TIMER='http://127.0.0.1:8787'
GAME='/Users/test/games/ddlc/DDLC.app'
CHAR='/Users/test/games/ddlc/DDLC.app/Contents/Resources/autorun/characters/monika.chr'
DDLCTOOL='/Users/test/games/glm-ddlc/ddlctool'
CLICLICK='/opt/homebrew/bin/cliclick'
_id=[0]

def http_json(url, data=None, timeout=30):
    req=urllib.request.Request(url, data=data, headers={'Content-Type':'application/json'} if data else {})
    return json.loads(urllib.request.urlopen(req, timeout=timeout).read())

def mcp(name, args=None):
    _id[0]+=1
    body=json.dumps({'jsonrpc':'2.0','id':_id[0],'method':'tools/call','params':{'name':name,'arguments':args or {}}}).encode()
    r=http_json(MCP, body)
    if 'error' in r: raise RuntimeError(r['error'])
    out=[]
    for c in r['result']['content']:
        if c.get('type')=='text':
            try: out.append(json.loads(c['text']))
            except Exception: out.append(c['text'])
    return out[0] if len(out)==1 else out

def timer(op): return http_json(f'{TIMER}/{op}')

def alive():
    return bool(subprocess.run(['pgrep','-f','DDLC.app/Contents'], capture_output=True, text=True).stdout.strip())

def brightness(path):
    from PIL import Image, ImageStat
    im=Image.open(path).convert('RGB').resize((32,18))
    return round(sum(ImageStat.Stat(im).mean)/3, 1)

# Sanity: prompt open, timer idle, name typed (visible in last screenshot)
assert alive(), 'game not running'
st0=timer('state')
assert not st0['running'] and not st0['stopped'] and st0['elapsed']==0.0, st0
assert os.path.exists(CHAR), 'monika.chr missing before run'

# Untimed prep: remove Monika so ch0_main jumps to ch0_kill
os.remove(CHAR)
print('monika removed; prompt still open, timer idle', flush=True)

# Press OK (name confirmed), THEN start timer
r=mcp('act', {'action': {'type':'key','key':'return'}})
t_ok=time.perf_counter()
print('OK pressed:', r, flush=True)
st=timer('start')
t0=st['t0']
t_start=time.perf_counter()
print('TIMER STARTED', st, flush=True)

# Let the opening fade-to-black + hold play (black start screen visible), then hold Ctrl to fast-skip dialogue
while time.perf_counter()-t0 < 2.80:
    time.sleep(0.004)
ctrl=subprocess.Popen([CLICLICK,'kd:ctrl'])
t_ctrl=time.perf_counter()
print('ctrl hold at %.3f' % (t_ctrl-t0), flush=True)

used_space=False
while alive() and time.perf_counter()-t0 < 9.0:
    if not used_space and time.perf_counter()-t_ctrl > 1.25:
        used_space=True
        print('fallback space spam at %.3f' % (time.perf_counter()-t0), flush=True)
        mcp('act', {'action': {'type':'spam','key':'space','count':30,'gap':0.01}})
    time.sleep(0.004)
t_exit1=time.perf_counter()
subprocess.Popen([CLICLICK,'ku:ctrl'])
st1=timer('state')
print('EXIT1 at %.3f timer=%s alive=%s ctrl_only=%s' % (t_exit1-t0, json.dumps(st1), alive(), not used_space), flush=True)
if alive():
    print('FAILED to exit ch0'); sys.exit(2)

# Relaunch immediately into the boot/s_kill_early splash
subprocess.Popen(['open', GAME])
t_launch=time.perf_counter()
print('LAUNCH at %.3f' % (t_launch-t0), flush=True)

# Wait for process then window (do NOT require alive before process spawns)
while time.perf_counter()-t_launch < 6.0 and not alive():
    time.sleep(0.01)
wid=None
while time.perf_counter()-t_launch < 9.0:
    out=subprocess.run([DDLCTOOL,'window'], capture_output=True, text=True).stdout.split()
    if len(out)==5 and out[0] != '0':
        wid=out[0]; break
    time.sleep(0.015)
t_window=time.perf_counter()
print('WINDOW', wid, 'at %.3f' % ((t_window-t0) if wid else -1), 'alive=', alive(), flush=True)
if not wid: sys.exit(3)

saw_black=saw_end=False
t_black=t_end=t_hang=t_ready=None
last_phase=None
path='/tmp/fast_poll.png'
while time.perf_counter()-t_launch < 18.0 and alive():
    subprocess.run(['/usr/sbin/screencapture','-x','-o','-l',wid,path], capture_output=True)
    try: b=brightness(path)
    except Exception: time.sleep(0.015); continue
    rel=time.perf_counter()-t0
    phase='black' if b<25 else ('mid' if b<160 else 'high')
    if phase!=last_phase:
        print('frame t=%.3f b=%.1f -> %s' % (rel,b,phase), flush=True)
        last_phase=phase
    if not saw_black and b<25:
        saw_black=True; t_black=rel; shutil.copy(path,'/tmp/fast_black.png')
    if saw_black and not saw_end and 40<=b<160:
        saw_end=True; t_end=rel; shutil.copy(path,'/tmp/fast_end.png')
    if saw_end and t_hang is None and b>=160:
        t_hang=rel; shutil.copy(path,'/tmp/fast_hang_start.png')
    if t_hang is not None and time.perf_counter()-t0 - t_hang >= 0.95:
        t_ready=time.perf_counter()-t0
        shutil.copy(path,'/tmp/fast_hang_visible.png')
        break
if t_ready is None:
    print('NO HANG DETECTED alive=',alive()); sys.exit(4)

# Stop the clock the moment the hanging CG is up
st2=timer('stop')
t_stop=time.perf_counter()
print('STOP at %.3f -> %s' % (t_stop-t0, json.dumps(st2)), flush=True)
# Save final clean frame
time.sleep(0.20)
subprocess.run(['/usr/sbin/screencapture','-x','-o','-l',wid,path], capture_output=True)
shutil.copy(path,'/tmp/fast_final_hanging.png')
print('TIMES', {'exit1':round(t_exit1-t0,3),'launch':round(t_launch-t0,3),'window':round(t_window-t0,3),'black':round(t_black,3) if t_black else None,'end':round(t_end,3) if t_end else None,'hang_start':round(t_hang,3),'hang_visible':round(t_ready,3),'stop':round(t_stop-t0,3)}, flush=True)
print('CHARS LEFT:', sorted(os.listdir(os.path.dirname(CHAR))), flush=True)
