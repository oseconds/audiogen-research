"""Prepare a blank run, check exact audio identities, or score a filled run."""
import argparse
import csv
import hashlib
import statistics
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE/'data' if (HERE/'data/length.csv').is_file() else HERE.parents[1]/'data/2026-12-26-astra'
SETS = ('channel', 'timing', 'monitoring', 'length', 'mix', 'sequence')


def index(data):
    items = {}
    for name in SETS:
        with (data/(name+'.csv')).open() as f:
            for row in csv.DictReader(f):
                path = name+'/'+row.get('file', 'sequence.wav')
                slot = row.get('slot', '1')
                code = path.split('/')[-1][0]
                group = name+'/'+row.get('mode',code) if name != 'sequence' else 'sequence'
                key = row.get('key', row.get('cue_expected'))
                response = row.get('response',row.get('observed'))
                if name == 'length':
                    group = name+'/'+path.split('.')[-1]
                    if row['status'] == 'key_exposed':
                        response = '?'
                    elif row['status'] == 'omitted':
                        response = 'OMIT'
                if (path,slot) in items:
                    raise ValueError('Duplicate trial')
                items[path,slot] = (group,key,response,row['sha256'])
    return items


def clean(s):
    return ' '.join(s.lower().split())


def report(items, answers):
    by_group = defaultdict(list)
    for uid,(group,key,_,_) in items.items():
        value = answers[uid].strip()
        if not value:
            raise ValueError('Empty response, use ? for abstention or OMIT for no input')
        by_group[group].append((key,value))
    for group, pairs in sorted(by_group.items()):
        valid = [(k,v) for k,v in pairs if v not in ('?', 'OMIT')]
        miss = sum(v=='OMIT' for _,v in pairs)
        prefix = f'{group:16} total {len(pairs):3} omitted {miss:2} abstained {len(pairs)-miss-len(valid):2}'
        if group == 'timing/B':
            err = [abs(int(k)-int(v)) for k,v in valid]
            result = f'MAE {statistics.mean(err):.2f} BPM' if err else 'no BPM'
        elif group.startswith('length/'):
            hits = sum(a==b for k,v in valid for a,b in zip(clean(k).split(),clean(v).split()))
            result = f'{hits}/{5*len(valid)} markers, {sum(clean(k)==clean(v) for k,v in valid)} exact files'
        else:
            hits = sum(clean(k)==clean(v) for k,v in valid)
            label = 'cue matches' if group.startswith('channel/') else 'correct overall'
            result = f'{hits}/{len(pairs)} {label}, {len(valid)} answered'
        print(prefix, result)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('action',choices=('baseline','template','verify','score'))
    p.add_argument('path',type=Path,nargs='?')
    p.add_argument('--data',type=Path,default=DATA)
    a = p.parse_args()
    items = index(a.data)
    if a.action == 'baseline':
        report(items, {u:r[2] for u,r in items.items()})
        return
    if not a.path:
        p.error('Supply a path')
    if a.action == 'verify':
        files = {u[0]:r[-1] for u,r in items.items()}
        for name,sha in files.items():
            if hashlib.sha256((a.path/name).read_bytes()).hexdigest()!=sha:
                raise ValueError('Audio mismatch: '+name)
        print(len(files),'file hashes matched')
    elif a.action == 'template':
        with a.path.open('x',newline='') as f:
            w = csv.writer(f,lineterminator='\n')
            w.writerow(['file','slot','response'])
            w.writerows((path,slot,'?') for path,slot in items)
    else:
        with a.path.open(encoding='utf-8-sig') as f:
            rows = list(csv.DictReader(f))
        answers = {(r['file'],r['slot']):r['response'] for r in rows}
        if len(rows)!=len(answers) or answers.keys()!=items.keys():
            raise ValueError('Mismatched trial list')
        report(items, answers)


if __name__ == '__main__':
    main()
