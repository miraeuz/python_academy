import ast, collections, contextlib, datetime, html, io, json, random, re, signal
from pathlib import Path
from extra import examples, scenarios
from rules import explain
R=Path(__file__).resolve().parents[1]
def load(p): return json.loads((R/p).read_text())
def save(p,v): (R/p).write_text(json.dumps(v,ensure_ascii=False,indent=2))
def clean(s): return html.unescape(re.sub('<[^>]+>',' ',s)).strip()
lesson=load('gen/lessons.json'); tasks=load('gen/practice.json'); n=lesson['num']; topics=lesson['topics']; half=(len(topics)+1)//2
rng=random.Random(620); seen=set(); inventory={}; scopes=set(); banks={}
def features(tree):
 defined={x.name for x in ast.walk(tree) if isinstance(x,ast.FunctionDef)}
 return {('mahalliy funksiya chaqiruvi' if isinstance(x,ast.Call) and isinstance(x.func,ast.Name) and x.func.id in defined else 'metod '+x.attr if isinstance(x,ast.Attribute) else 'chaqiruv '+x.func.id if isinstance(x,ast.Call) and isinstance(x.func,ast.Name) else type(x).__name__) for x in ast.walk(tree) if not isinstance(x,(ast.Load,ast.Store))}
def shape(src):
 tree=ast.parse(src); names={}
 for x in ast.walk(tree):
  if isinstance(x,ast.Name) and x.id not in dir(__builtins__): x.id=names.setdefault(x.id,'v'+str(len(names)))
 return ast.dump(tree)
def run(src,stdin=''):
 out=io.StringIO(); lines=iter(stdin.splitlines())
 signal.alarm(2)
 try:
  with contextlib.redirect_stdout(out): exec(src,{'input':lambda *a:next(lines)})
 finally: signal.alarm(0)
 return out.getvalue().rstrip('\n')
for t in topics:
 for b in t['blocks']:
  if b['t']=='code':
   try: scopes.update(features(ast.parse(b['code'])))
   except SyntaxError: pass
save('scope.json',{'allow':sorted(scopes),'default':'deny'})
def allowed(src):
 try:return features(ast.parse(src))<=scopes
 except SyntaxError:return False
def apportion(weights,total):
 s=sum(weights); a=[w*total//s for w in weights]
 for i in sorted(range(len(a)),key=lambda i:-(weights[i]*total%s))[:total-sum(a)]:a[i]+=1
 return a
for t in topics:
 evidence={}
 for j,b in enumerate(t['blocks']):
  if b['t']=='code':
   try: fs=features(ast.parse(b['code']))
   except SyntaxError:continue
   for f in fs:evidence.setdefault(f,f"{t['id']} · {j+1}-blok")
 inventory[t['id']]=[{'id':t['id']+'.c'+str(i+1),'text':k,'evidence':evidence[k]} for i,k in enumerate(sorted(evidence)) if k.startswith(('metod ','chaqiruv ')) or k in ('Slice','Global','FormattedValue','BoolOp','Compare','Add','Mult','Subscript','Tuple','FunctionDef','Assign','JoinedStr','Mod','FloorDiv','Pow')]
save('concepts.json',inventory)
for mode in ('exam','sample'):
 pre=mode[0].upper();qs=[];ps=[];dist=[]
 for part,group in enumerate((topics[:half],topics[half:]),1):
  size=100 if mode=='exam' else 30
  quotas=apportion([max(1,len(inventory[t['id']])) for t in group],size)
  types=sum(([k]*v for k,v in zip(['single_choice','multiple_choice','true_false','fill_blank','output'],apportion([40,15,10,15,20],size))),[]);rng.shuffle(types)
  for t,quota in zip(group,quotas):
   tid=t['id']; pool=[p for p in tasks if p['topic']==tid and p['kind']=='prog' and allowed(p['solution'])];rng.shuffle(pool)
   candidates=[]
   for j,b in enumerate(t['blocks']):
    if b['t']=='code':
     for data in (['12\n8\n2\n','12 8 2\n'] if 'input(' in b['code'] else ['']): candidates.append((t['short'],b['code'],data,None))
   for x in t['ex']:
    if x.get('code'):candidates.append((t['short'],x['code'],'',x.get('why')))
   for p in pool:
    for case in p['tests'][:1]:candidates.append((p['title'],p['solution'],case['stdin'],None))
   candidates.extend((t["short"],src,"",None) for src in examples(int(tid.split(".")[-1])))
   rng.shuffle(candidates)
   candidates[:0]=scenarios(int(tid.split(".")[-1]),mode)
   taken=0
   remaining={c['text'] for c in inventory[tid]}
   while candidates:
    def merit(c):
     try:return len(features(ast.parse(c[1])) & remaining)
     except SyntaxError:return -1
    best=max(range(len(candidates)),key=lambda j:merit(candidates[j]))
    title,src,stdin,why=candidates.pop(best)
    if taken==quota:break
    if not allowed(src):continue
    try:
     key=shape(src); real=run(src,stdin)
    except Exception:continue
    if key in seen or not real or len(real)>260:continue
    remaining-=features(ast.parse(src));seen.add(key);typ=types.pop();taken+=1
    qid=f'{pre}-{part}-{len(qs)-(part-1)*size+1:03}'; flags=features(ast.parse(src));concepts=[c['id'] for c in inventory[tid] if c['text'] in flags]
    lead=f'{title}. '+('Kirish qiymatlari (har biri alohida qatorda):\n'+stdin.strip('\n')+'\n' if stdin else '')
    question=lead+'Kodni bajarganda ekranda nima chiqadi?';ans=[real];opts=[]
    if typ=='single_choice':
     wrong=[real[::-1],real.upper(),real.lower(),real.splitlines()[0],str(len(real)),'None','0','Xato']; values=[real]+list(dict.fromkeys(x for x in wrong if x!=real))[:3];rng.shuffle(values);ans=[chr(65+values.index(real))];opts=values
    elif typ=='true_false':
     claim=real if rng.randrange(2) else real+'!';question=lead+'Natija quyidagiga aynan tengmi?\n'+claim;opts=['Rost','Yolg‘on'];ans=['A' if claim==real else 'B']
    elif typ=='multiple_choice':
     opts=[f'Chiqish {len(real.splitlines())} qatordan iborat.',f'Birinchi chiqarilgan belgi: {real[0]!r}.',f'Chiqish {len(real.splitlines())+1} qatordan iborat.',f'Oxirgi chiqarilgan belgi: {("X" if real[-1]!="X" else "Y")!r}.'];good=opts[:2];rng.shuffle(opts);ans=[chr(65+i) for i,v in enumerate(opts) if v in good];question=lead+'Natijaga mos ikkita tavsifni belgilang.'
    elif typ=='fill_blank':question=lead+'Natijaning oxirgi qatorini yozing.';ans=[real.splitlines()[-1]]
    qs.append(dict(id=qid,topic=tid,concepts=concepts,part=part,type=typ,difficulty=['easy','medium','hard'][min(2,(taken-1)*3//quota)],question=question,code=src,options=[dict(id=chr(65+i),text=v) for i,v in enumerate(opts)],answer=ans,explanation=clean(why) if why else explain(src,real),verified_by='exec'))
   if taken!=quota:print('shortage',mode,tid,taken,quota)
   dist.append(dict(topic=tid,title=t['title'],part=part,questions=taken,concepts=len(inventory[tid])))
  pract=[p for p in tasks if p['topic'] in {t['id'] for t in group} and p['kind']=='prog' and allowed(p['solution']) and len(p['tests'])>=4];rng.shuffle(pract);target=10 if mode=='exam' else 3
  for p in pract:
   if sum(x['unit']==part for x in ps)==target:break
   key=shape(p['solution'])
   if key in seen:continue
   seen.add(key);tests=[]
   for j,c in enumerate(p['tests']):
    assert run(p['solution'],c['stdin']).rstrip()==c['expect'].rstrip()
    tests.append(dict(input=c['stdin'],output=c['expect'],hidden=j>=2))
   pid=f'{pre}-P-{len(ps)+1:02}';(R/'solutions'/f'{pid}.py').write_text(p['solution'])
   ps.append(dict(id=pid,unit=part,topics=[p['topic']],title=p['title'],statement=clean(p['prompt']),input_example=tests[0]['input'],output_example=tests[0]['output'],tests=tests,reference_solution=p['solution'],points=5))
 # Assign difficulty by program structure, then enforce the requested quotas.
 ranked=sorted(qs,key=lambda q:(len(list(ast.walk(ast.parse(q['code'])))),len(q['code'])))
 cut1,mid,_=apportion([30,45,25],len(qs))
 for j,q in enumerate(ranked): q['difficulty']='easy' if j<cut1 else 'medium' if j<cut1+mid else 'hard'
 singles=[q for q in qs if q['type']=='single_choice'];letters=list(range(4))*(len(singles)//4);rng.shuffle(letters)
 for q,target in zip(singles,letters):
  ix=ord(q['answer'][0])-65;opts=q['options'];opts[target]['text'],opts[ix]['text']=opts[ix]['text'],opts[target]['text'];q['answer']=[chr(65+target)]
 bank=dict(meta=dict(bo_lim=n,academy='Mirae Academy',course='Python Academy',bank=mode,generated=str(datetime.date.today()),language='uz-Latn'),topics_distribution=dist,questions=qs,practical_problems=ps);save('bank/'+mode+'.json',bank);banks[mode]=bank;print(mode,len(qs),len(ps))
report=['| Tushuncha | Imtihon | Namuna |','|---|---|---|']
for cs in inventory.values():
 for c in cs:report.append('| '+' | '.join([c['id']+' '+c['text']]+[', '.join(q['id'] for q in b['questions'] if c['id'] in q['concepts']) or '—' for b in banks.values()])+' |')
(R/'qamrov_hisoboti.md').write_text('\n'.join(report))
