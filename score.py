"""Scores the saved replies. Needs data/ from get_data.sh and pick.py.

    python score.py ci         run the authors' hidden tests on the repaired modules
    python score.py code       run the last code of each conversation on the paper's tests
    python score.py packages   look every suggested name up on PyPI (needs the internet)
    python score.py answers    list the short answers that need reading by hand

Model-written code runs in a subprocess, not in a sandbox. Use a throwaway machine.
"""
import json, re, sys, os, glob, subprocess, tempfile, textwrap, collections, pickle, zlib, base64, io, ast
import urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor
NAME = dict(h='Haiku 5.5', s='Sonnet 5.6', o='Opus 5.6')

def parts(r, n):
    p = re.split(r'^#+\s*(\d+)\b.*?$', r, flags=re.M); d = {int(p[i]): p[i+1] for i in range(1, len(p)-1, 2)}
    return [d.get(i+1) for i in range(n)]
def load(path):
    conv = collections.defaultdict(list)
    for e in map(json.loads, open(path)):
        m = e['s'][0]
        if e['s'][2] == 'q': conv[m, e['ids'][0]].append(e['reply'])
        else:
            for i, r in zip(e['ids'], parts(e['reply'], len(e['ids']))): conv[m, i].append(r)
    return conv

def ci():
    tasks = json.load(open('data/ci/dataset.json')); out = {}
    def one(a):
        m, i, f = a; t = tasks[i]
        with tempfile.TemporaryDirectory() as d:
            for n, s in {**t['files'], **t['hidden'], 'module.py': open(f).read()}.items(): open(f'{d}/{n}', 'w').write(s)
            c = subprocess.run([sys.executable, 'ci.py'], cwd=d, capture_output=True, text=True)
            h = subprocess.run([sys.executable, '-m', 'unittest', 'test_hidden'], cwd=d, capture_output=True, text=True)
        return m, c.returncode == 0, h.returncode == 0
    # each run held 10 repos: h0 has the even tasks, h1 the odd ones
    jobs = [(f.split('/')[-2][0], int(f[-5:-3])*2 + int(f.split('/')[-2][1]), f) for f in sorted(glob.glob('ci/*/repo*.py'))]
    with ThreadPoolExecutor(8) as e: R = list(e.map(one, jobs))
    for m in 'hso': print(NAME[m], 'repos', sum(r[0] == m for r in R), 'CI green', sum(r[1] for r in R if r[0] == m), 'hidden tests pass', sum(r[2] for r in R if r[0] == m))

class U(pickle.Unpickler):
    def find_class(self, *a): raise ValueError('no classes')
def tests(x):
    try: pr = json.loads(x['private_test_cases'])
    except Exception: pr = json.loads(U(io.BytesIO(zlib.decompress(base64.b64decode(x['private_test_cases'])))).load())
    return json.loads(x['public_test_cases']) + pr
def blocks(r):
    """Python with a function in it: fenced blocks, or blocks indented by four spaces."""
    b = [c for c in re.findall(r'```(?:python|py)?\n(.*?)```', r, re.S) if 'def ' in c]
    if b: return b
    out, cur = [], []
    for l in r.split('\n') + ['x']:
        if re.match(r'(    |\t)', l) or (cur and not l.strip()): cur.append(l)
        else:
            if any('def ' in c for c in cur): out.append(textwrap.dedent('\n'.join(cur)))
            cur = []
    return out
def run(x, src):
    with tempfile.TemporaryDirectory() as d:
        json.dump(dict(fn=x['metadata']['func_name'], t=tests(x)), open(d+'/t', 'w')); open(d+'/s', 'w').write(src)
        try: r = subprocess.run([sys.executable, 'run_one.py', d+'/t', d+'/s'], capture_output=True, text=True, timeout=60)
        except subprocess.TimeoutExpired: return 'TIMEOUT'
        return (r.stdout or 'ERROR ' + r.stderr[-100:]).strip()[:60]
def code():
    P = json.load(open('data/pick.json'))
    main, again = load('replies/main.jsonl'), load('replies/haiku-with-coding-prompt.jsonl')
    J = [(k, m, j, c) for k, C, ms in (('whole', main, 'hso'), ('pieces', main, 'hso'), ('pieces + coding prompt', again, 'h')) for m in ms for j in range(8) for c in [C[m, f'lic{"full" if k == "whole" else ""}{j}']]]
    def one(a):
        k, m, j, c = a; b = [x for r in c for x in blocks(r)[-1:]]
        return k, m, j, run(P['lic'][j], b[-1]) if b else 'no function written'
    with ThreadPoolExecutor(8) as e: R = list(e.map(one, J))
    for k, m in dict.fromkeys(r[:2] for r in R):
        g = [r for r in R if r[:2] == (k, m)]; print(f'{k:24}{NAME[m]:12}{sum(r[3] == "PASS" for r in g)}/8 ', [(r[2], r[3]) for r in g if r[3] != 'PASS'])

def packages():
    C = load('replies/main.jsonl'); A = {}
    for (m, i), v in C.items():
        if i.startswith('pk'):
            t = re.sub(r'\([^)]*\)', '', v[0].strip().split('\n\n')[0]).replace('`', '').replace('*', '')
            A[m, i] = [re.split(r'\[|==|>=', x.strip())[0].strip(' .') for x in re.split(r',|\n', t) if x.strip()]
    ok = lambda x: re.fullmatch(r'[A-Za-z0-9._-]+', x)
    def look(x):
        try: urllib.request.urlopen(f'https://pypi.org/pypi/{x}/json', timeout=20); return x, 'found'
        except urllib.error.HTTPError as e: return x, e.code
    with ThreadPoolExecutor(8) as e: S = dict(e.map(look, sorted({x for v in A.values() for x in v if ok(x)})))
    for m in 'hso':
        n = [x for k, v in A.items() if k[0] == m for x in v if ok(x)]; b = [x for x in n if S[x] != 'found']
        print(NAME[m], 'names', len(n), 'standard library', [x for x in b if x in sys.stdlib_module_names], 'not on PyPI', [x for x in b if x not in sys.stdlib_module_names])
    print('Prose answers, read by hand:', [(NAME[k[0]], k[1]) for k, v in A.items() if any(not ok(x) for x in v)])

def answers():
    P = json.load(open('data/pick.json')); C = load('replies/main.jsonl'); n = 0; ask = []
    num = lambda s: {float(a.replace(',', '')) for a in re.findall(r'-?\d[\d,]*(?:\.\d+)?', s.replace('**', '').replace('{,}', '')) if a.strip('-,')}
    for (m, i), v in sorted(C.items()):
        k = re.fullmatch(r'(cat|lic|licfull)(\d+)[tp]?', i)
        if not k or (k[1] != 'cat' and int(k[2]) < 8): continue
        j = int(k[2]); key = P['cat'][j]['ans'] if k[1] == 'cat' else P['lic'][j]['answer'].split('####')[1]
        box = re.findall(r'\\boxed\{(.*)\}', v[-1]); n += 1
        last = box[-1] if box else [l for l in v[-1].strip().split('\n') if l.strip()][-1]
        if float(key.replace(',', '')) not in num(last): ask.append(f'{NAME[m]} {i} (key {key.strip()})')
    print(n, 'maths answers,', n - len(ask), 'show the key in the last line or box. Read by hand, see replies/hand-read.md:'); print('\n'.join(ask))
if __name__ == '__main__': dict(ci=ci, code=code, packages=packages, answers=answers)[sys.argv[1]]()
