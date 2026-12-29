
import sys,json,re
from typing import *
import collections,math,itertools,functools,heapq,bisect
from collections import *
from math import *
T=json.load(open(sys.argv[1]));src=open(sys.argv[2]).read();g=dict(globals());g['__name__']='x'
exec(src,g)
f=None
if 'Solution' in g: f=getattr(g['Solution'](),T['fn'],None)
f=f or g.get(T['fn'])
if f is None:
    names=re.findall(r'^def (\w+)',src,re.M)
    f=g[names[-1]] if names else None
bad=0
for t in T['t']:
    a=[json.loads(l) for l in t['input'].split('\n') if l.strip()];e=json.loads(t['output'])
    try: r=f(*a)
    except Exception as z: r=repr(z)
    if isinstance(r,tuple): r=list(r)
    r=json.loads(json.dumps(r,default=str))
    if r!=e: bad+=1;last=(str(a)[:120],str(e)[:60],str(r)[:80])
print('PASS' if not bad else f'FAIL {bad}/{len(T["t"])} {last}')
