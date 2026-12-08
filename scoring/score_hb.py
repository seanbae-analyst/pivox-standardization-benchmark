import json,glob,os
H='/home/claude/exp/hard'
G=json.load(open(f'{H}/gold/gold_final.json'))
def ok(a,g):
    if a is None: return False
    if isinstance(g,str): return str(a).strip().replace(' ','')==g.strip().replace(' ','')
    try: a=float(str(a).replace(',','').replace('%',''))
    except: return False
    return abs(a-g)<=max(0.011,abs(g)*0.005)
if __name__=='__main__':
    res={}
    for f in sorted(glob.glob(f'{H}/runs_b/out_*.json')):
        run=os.path.basename(f)[4:-5]
        try: out=json.load(open(f))
        except Exception as e: print('bad',run,e); continue
        per={k:ok(out.get(k),g) for k,g in G.items()}
        lg=f'{H}/runs_b/log_{run}.jsonl'; nq=sum(1 for _ in open(lg)) if os.path.exists(lg) else None
        res[run]={'correct':sum(per.values()),'n':len(per),'queries':nq,'per':per}
        print(f'{run:20s} {sum(per.values())}/{len(per)} q={nq}')
    json.dump(res,open(f'{H}/runs_b/scores.json','w'),indent=1)
