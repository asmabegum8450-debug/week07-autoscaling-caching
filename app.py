import os,time,json,socket
import redis
from flask import Flask, jsonify, request
app=Flask(__name__)
r=redis.Redis(host='redis',decode_responses=True,socket_timeout=2)
@app.get('/healthz')
def health(): return {'ok':True}
@app.get('/api/data/<key>')
def data(key):
    k='data:'+key
    value=r.get(k)
    status='HIT' if value is not None else 'MISS'
    if value is None:
        time.sleep(.5)
        value=json.dumps({'id':key,'result':'Computed data'})
        r.set(k,value,ex=60)
    return jsonify(data=json.loads(value),pod=socket.gethostname()),200,{'X-Cache':status,'Cache-Control':'no-store'}
@app.get('/api/compute')
def compute():
    end=time.process_time()+.08
    while time.process_time()<end: sum(i*i for i in range(1000))
    return {'pod':socket.gethostname()}
@app.get('/')
def index():
    return '''<h1>Redis Cache & Auto-Scaling Demo</h1><input id="key" value="demo"><button onclick="run()">Fetch data</button><pre id="out"></pre><script>async function run(){let t=performance.now();let r=await fetch('/api/data/'+encodeURIComponent(document.getElementById('key').value));let d=await r.json();document.getElementById('out').textContent=JSON.stringify({status:r.status,cache:r.headers.get('X-Cache'),ms:Math.round(performance.now()-t),data:d},null,2)}</script>'''
