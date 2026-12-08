import sys,time
sys.path.insert(0,'/home/claude/esdg3/esdg')
from synthgen.config import GenConfig
from synthgen.pipeline import generate, write_bundle
t=time.time()
cfg=GenConfig(seed=77,n_customers=2000,n_products=400,n_vendors=120,orders_per_customer=8.0,
  n_extra_tables=600,trap_table_rate=0.5,code_table_rate=0.3,unit_scale_rate=0.5,
  name_noise_rate=0.35,code_variant_rate=0.25,quality_error_rate=0.05,
  error_mix={'whitespace_case':1.0,'date_format':1.0,'duplicate_row':0.5,'typo':0.5},n_biz_qa=0)
write_bundle(generate(cfg),'/home/claude/exp/hard/gen')
print('sec',time.time()-t)
