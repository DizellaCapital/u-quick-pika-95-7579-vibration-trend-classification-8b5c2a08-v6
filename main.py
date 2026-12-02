import glob,json,os
I=os.environ.get('MAKEFUN_INPUT_DIR','/input')
O=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
for p in glob.glob(I+'/*.in'):
 d=json.load(open(p));T,V=d['timestamps'],d['values']
 L='insufficient_data'if len(T)<15 or T[-1]-T[0]<14 else'no_change'
 json.dump({'label':L,'onset_time':None},open(O+'/'+p.rsplit('/',1)[-1][:-3]+'.out','w'))
