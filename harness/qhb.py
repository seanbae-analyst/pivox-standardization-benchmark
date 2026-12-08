import sys,sqlite3,time,json,os,io
run,sql=sys.argv[1],sys.argv[2]
p=run.split('_'); cond=p[1]; budget=int(p[3].rstrip('k'))*1000
db='/home/claude/exp/hard/data/%s.db'%{'A':'raw','D':'std'}[cond]
cf='/home/claude/exp/hard/runs_b/used_'+run+'.json'
used=json.load(open(cf))['used'] if os.path.exists(cf) else 0
buf=io.StringIO(); err=None; t=time.time()
if used>=budget:
    print(f'BUDGET EXHAUSTED: you have used your {budget:,}-token data budget. No more data can be returned. Write your answers now.'); err='budget'
else:
    try:
        con=sqlite3.connect('file:'+db+'?mode=ro',uri=True)
        con.set_progress_handler(lambda: 1 if time.time()-t>30 else 0,100000)
        cur=con.execute(sql); buf.write(('\t'.join(c[0] for c in cur.description) if cur.description else '')+'\n')
        for r in cur.fetchmany(60): buf.write('\t'.join('' if x is None else str(x) for x in r)+'\n')
    except Exception as e:
        err=str(e); buf.write('ERROR: '+err+'\n')
    out=buf.getvalue(); cost=max(1,len(out)//3); left=budget-used
    if cost>left:
        out=out[:left*3]+'\n[TRUNCATED: data budget reached]\n'; cost=left
    used+=cost; print(out,end='')
    print(f'[data tokens used: {used:,} / {budget:,}]')
    json.dump({'used':used},open(cf,'w'))
open('/home/claude/exp/hard/runs_b/log_'+run+'.jsonl','a').write(json.dumps({'t':time.time(),'err':err,'used':used})+'\n')
