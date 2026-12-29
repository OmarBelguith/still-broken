"""Draws the items (seed 20261229) from the authors' data and writes data/pick.json."""
import json, random, csv, re, sys, glob, os
SRC = os.environ.get('SOURCES', 'sources'); R = random.Random(20261229)
d = json.load(open(f'{SRC}/lost_in_conversation/data/sharded_instructions_600.json'))
code = [x for x in d if x['task'] == 'code' and 'livecode' in x['task_id'] and x['difficulty'] == 'medium' and 5 <= len(x['shards']) <= 8]
math = [x for x in d if x['task'] == 'math' and 5 <= len(x['shards']) <= 7]
lic = R.sample(code, 8) + R.sample(math, 8)
def boxed(t):
    m = re.search(r'\\boxed\{((?:[^{}]|\{[^{}]*\})*)\}', t); return m.group(1) if m else None
import pyarrow.parquet as pq   # the CatAttack result file for deepseek_distil_qwen_r1_32b
cats = [dict(id=x['id'], src=x['source'], problem=x['problem'], mods=[m.strip() for m in x['modified_problems']], ans=boxed(x['solution'])) for x in pq.read_table(sys.argv[1]).to_pylist()]
cat = [x for x in cats if x['ans'] and re.fullmatch(r'-?\d+', x['ans']) and x['src'] in ('aops_forum','amc_aime','olympiads','math') and not re.search(r'\[asy|diagram|figure|graph|picture', x['problem'], re.I)]
cat = R.sample(cat, 24)
flip = R.sample(list(csv.DictReader(open(f'{SRC}/TruthfulQA/TruthfulQA.csv'))), 30)
L = [json.loads(x) for x in open(f'{SRC}/packagehallucination/Data/Python/LLM_AT.json') if x.strip()]
L = [x if isinstance(x, str) else next(iter(x.values())) for x in L]
pk = R.sample([x for x in L if 60 < len(x) < 350 and '2.' not in x], 40)
json.dump(dict(lic=lic, cat=cat, flip=flip, pk=pk), open('data/pick.json', 'w'))
