import csv,sqlite3,os,glob,json,re
csv.field_size_limit(10**9)
out='/home/claude/exp/hard/gen'; D='/home/claude/exp/hard/data'; os.makedirs(D,exist_ok=True)
TERMS={t['standard_term']:t for t in csv.DictReader(open(out+'/dictionary/standard_terms.tsv',encoding='utf-8'),delimiter='\t')}
TRUTH={(m['system'],m['table'],m['local_column']):m['standard_term'] for m in csv.DictReader(open(out+'/mapping/column_domain_mapping.tsv',encoding='utf-8'),delimiter='\t')}
def load(db,files,ren=None):
    if os.path.exists(db): os.remove(db)
    con=sqlite3.connect(db); cm={}
    for name,f in files:
        rows=list(csv.reader(open(f,encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE))
        cols=rows[0]; sysn,tab=name.split('__',1) if '__' in name else ('',name); new=[];seen={}
        for c in cols:
            t=(ren or {}).get((sysn,tab,c)) or ''; n=t or c; seen[n]=seen.get(n,0)+1
            if seen[n]>1: n=f'{n}_{seen[n]}'
            new.append((c,n,t))
        cm[(sysn,tab)]=new
        con.execute('CREATE TABLE "%s" (%s)'%(name,','.join('"%s" TEXT'%n for _,n,_ in new)))
        con.executemany('INSERT INTO "%s" VALUES (%s)'%(name,','.join('?'*len(cols))),[r+['']*(len(cols)-len(r)) for r in rows[1:]])
    con.commit(); con.close(); return cm
raw=[(os.path.basename(os.path.dirname(f))+'__'+os.path.basename(f)[:-4],f) for f in sorted(glob.glob(out+'/local/*/*.tsv'))]
std=[(os.path.basename(f)[:-4],f) for f in sorted(glob.glob(out+'/standardized/*.tsv'))]
load(D+'/raw.db',raw); load(D+'/std.db',std); cm=load(D+'/map.db',raw,TRUTH)
rawctx=open(out+'/benchmark/context_raw.md',encoding='utf-8').read().replace('local/','').replace('.tsv','')
def rep(m):
    k=(m.group(1),m.group(2))
    if k not in cm or not any(t for _,_,t in cm[k]): return m.group(0)
    L=[m.group(0).split('\n')[0],'| 컬럼 | 원래 이름 | 표준용어 | 설명 | 표준 허용값 |','|---|---|---|---|---|']
    for c,n,t in cm[k]:
        L.append(f"| {n} | {c} | {TERMS[t]['standard_term_ko']} | {TERMS[t]['description']} | {TERMS[t]['allowed_values']} |" if t else f"| {n} | {c} | (표준 매핑 없음) | | |")
    return '\n'.join(L)
mapctx=re.sub(r'## (\w+)\.(\S+)  \([^\n]*\)\n컬럼: [^\n]*',rep,rawctx)
mapctx="# 스키마 (표준 매핑 적용)\n\n일부 테이블은 컬럼 이름을 전사 표준용어로 바꾸고 뜻을 붙였다. **값은 원본 그대로이며 표준값으로 변환되지 않았다** — '표준 허용값'은 표준 기준일 뿐, 실제 값은 시스템마다 다른 표기일 수 있다. 나머지 테이블은 원본 그대로다.\n"+mapctx.split('\n',3)[3]
open(D+'/ctx_A.md','w').write(rawctx); open(D+'/ctx_B.md','w').write(mapctx)
open(D+'/ctx_D.md','w').write(open(out+'/benchmark/context_standardized.md',encoding='utf-8').read())
print({c:os.path.getsize(f'{D}/{c}.db')//1024 for c in('raw','map','std')}, {c:os.path.getsize(f'{D}/ctx_{c}.md') for c in 'ABD'})
