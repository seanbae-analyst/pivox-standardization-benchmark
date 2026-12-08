import sys,sqlite3,time,json
run,sql=sys.argv[1],sys.argv[2]
cond=run.split('_')[1]
db='/home/claude/exp/hard/data/%s.db'%{'A':'raw','B':'map','D':'std'}[cond]
t=time.time();err=None
try:
    con=sqlite3.connect('file:'+db+'?mode=ro',uri=True)
    con.set_progress_handler(lambda: 1 if time.time()-t>30 else 0,100000)
    cur=con.execute(sql); print('\t'.join(c[0] for c in cur.description) if cur.description else '')
    for r in cur.fetchmany(60): print('\t'.join('' if x is None else str(x) for x in r))
except Exception as e:
    err=str(e); print('ERROR:',err)
open('/home/claude/exp/hard/runs/log_'+run+'.jsonl','a').write(json.dumps({'t':time.time(),'err':err})+'\n')
