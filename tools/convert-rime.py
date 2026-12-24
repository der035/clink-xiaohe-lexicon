#!/usr/bin/env python3
"""Convert explicitly annotated Rime rows into exact whole-reading Clink CIME TSV.
No external dependencies. Preserve frequency ranking within each reading.
"""
import argparse, collections, re, pathlib, unicodedata
p=argparse.ArgumentParser()
p.add_argument('inputs',nargs='+',type=pathlib.Path)
p.add_argument('--output',type=pathlib.Path,required=True)
p.add_argument('--limit',type=int,default=16)
p.add_argument('--probe',action='store_true')
a=p.parse_args()
if not 1 <= a.limit <= 16: p.error('--limit must be 1..16')
rows=collections.defaultdict(dict)
n=0
for path in a.inputs:
    for line in path.read_text(encoding='utf-8-sig').splitlines():
        if not line.strip() or line.lstrip().startswith('#'): continue
        fields=line.split('\t')
        if len(fields)<2: continue
        word=unicodedata.normalize('NFC',fields[0].strip())
        syllables=fields[1].lower().replace('ü','v').split()
        if not word or not syllables or not all(re.fullmatch('[a-z]+',s) for s in syllables): continue
        if not all('\u3400' <= c <= '\u9fff' for c in word): continue
        try: weight=int(fields[2]) if len(fields)>2 else 1
        except ValueError: continue
        reading=''.join(syllables)
        rows[reading][word]=max(rows[reading].get(word,0),weight)
        n+=1
if a.probe:
    # Deliberately distinct sentinels for runtime path verification.
    # Full reading: a ba si wang chao; Xiaohe: aa ba si wh ic.
    rows['abasiwangchao']['阿拔斯王朝【全拼表】']=10**12
    rows['aabasiwhic']['阿拔斯王朝【双拼码表】']=10**12
    # Second control: a ba la qi ya -> aa ba la qi ya.
    rows['abalaqiya']['阿巴拉契亚【全拼表】']=10**12
    rows['aabalaqiya']['阿巴拉契亚【双拼码表】']=10**12
    # Known missing expressions from prior device testing; manually added.
    rows['wumenwupai']['无门无派']=100
    rows['cipinpaixu']['词频排序']=100
if not rows: raise SystemExit('No valid rows')
a.output.parent.mkdir(parents=True,exist_ok=True)
with a.output.open('w',encoding='utf-8',newline='\n') as out:
    for reading, words in sorted(rows.items()):
        ranked=sorted(words,key=lambda word:-words[word])[:a.limit]
        out.write('\t'.join([reading,*ranked])+'\n')
print(f'{n} source rows, {len(rows)} unique readings, {sum(min(a.limit,len(x)) for x in rows.values())} candidates')
