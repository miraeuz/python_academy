import json,sys,re
from pathlib import Path
from textwrap import indent
from html import escape
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from packaging_labs import ROOT,intro,toml
import tomllib
q=['a','none','A_B','x','b']
ds=[{'a':'1.2.0'}, {}, {'A-B':'1.0.0','a.b':'2.0.0','gone':'0.0.1'}, {'x':'1.2.1','a':'1.0.0'}, {'a':'1.0.0','b':'2.0.0'}]
cs=[{'a':['1.2.0','1.10.0','1.10.0','2.0.0'],'b':['1.2.0']},{},{'A-B':['1.0.0']},{'x':['1.1.0','1.2.1','1.2.2'],'z':[]},{'a':['1.0.0','1.3.0'],'b':['1.0.0','1.4.0']}]
envs=[{'a':{'x':'1','b':'2'},'b':{'x':'2'},'clone':{'x':'1','b':'2'}},{},{'A_B':{},'x':{}},{'x':{'b':'2','z':'3'},'dev':{'b':'2','k':'3'}},{'b':{'x':'2'},'c':{'x':'1'}}]
ps=[({'a':'*','b':'==1'},{'b':'*','x':'*'},{'a':('==2',['h','a']),'b':('==2',['h']),'c':('==1',[])},{'b':('==3',[])}),({},{},{},{}),({'a':'==1'},{'A_B':'*'},{},{'A_B':('==1',['x'])}),({'x':'==2','y':'*'},{'x':'==2'},{'x':('==2',[])},{'x':('==2',[])}),({'b':'*'},{},{'p':('==2',['y'])},{})]
graphs=[{'a':['b','c'],'b':['c','deep'],'c':[]},{},{'A_B':['x'],'x':['A_B'],'root':['x']},{'x':['b','y'],'y':['b'],'u':[]},{'b':[],'extra':['b']}]
lines=['# pins\na==1.2.0\nb>=1.0.0\na==1.0.0\na==1.0.0','', 'A_B\nx>=0.1.0\n # note','  x>=1.0.0\nx==2.0.0\ny','b==2.0.0']
proj={'name':'a-kit','version':'1.2.0','description':' Demo ','readme':'README.md','requires-python':'>=3.11','authors':[{'name':'Ali'},{'email':'dev@example.org'}],'dependencies':['b','x'],'optional-dependencies':{'a':['b','c']},'scripts':{'a':'a_kit.cli:start','alias':'a_kit.cli:start','bad':'missing:f'}}
projects=[proj,{}, {'name':'A_B','version':'1','scripts':{'x':'broken'}}, {'name':'x','description':' ','readme':'doc.md','scripts':{'x':'x:go'},'optional-dependencies':{'x':['a']}},{'name':'b','version':'2.0.0','readme':'readme.txt','dependencies':['x']}]
paths=[['pyproject.toml','README.md','LICENSE','src/a_kit/__init__.py','src/a_kit/cli.py','dist/a_kit-1.2.0.tar.gz','dist/a.whl'],[],['pyproject.toml','src/A_B/__init__.py'],['src/x.py','dist/x.whl','doc.md'],['readme.txt','dist/b-2.0.0.tar.gz','src/b/__init__.py','src/b/__pycache__/bad.py']]
bank=[]
for file in sorted(ROOT.glob('*.txt')):
 topic=file.stem
 for i,row in enumerate(file.read_text().splitlines(),1):
  title,prompt,e=row.split('|');files=[];prefix='';setup=[];args=[]
  if topic=='11.1':
   params='d, c, q';args=list(zip(ds,cs,q))
   if 'ver' in e:setup=['def ver(text):','    return tuple(map(int,text.split(".")))']
  elif topic=='11.2':
   params='env, q, nom, prefix, base';args=[(envs[j],q[j],['x','none','a','b','x'][j],'/env' if j%2==0 else '/usr','/usr') for j in range(5)]
  elif topic=='11.3':
   params='f, lock, q';prefix='import tomllib\nimport json\nfrom pathlib import Path\n';setup=["doc=tomllib.loads(Path(f).read_text(encoding='utf-8'))","locked=json.loads(Path(lock).read_text(encoding='utf-8'))","p=doc.get('packages',{})","d=doc.get('dev-packages',{})","l=locked.get('default',{})","dev=locked.get('develop',{})"]
   for j,(p,d,l,v) in enumerate(ps):
    f=f'env{j}/Pipfile';lf=f+'.lock';args.append((f,lf,q[j]))
    files += [dict(name=f,code=toml({'packages':p,'dev-packages':d} if j!=1 else {})),dict(name=lf,code=json.dumps({k:{n:{'version':t,'hashes':hs} for n,(t,hs) in val.items()} for k,val in [('default',l),('develop',v)]} if j!=1 else {}))]
  elif topic=='11.4':
   params='s, g, q, v';args=list(zip(lines,graphs,q,['1.2.0','0.0.0','2.3.0','2.0.0','2.0.0']))
   if 'rows' in e or 'names' in e:setup+=["rows=[x.strip() for x in s.splitlines() if x.strip() and not x.strip().startswith('#')]"]
   if 'names' in e:setup+=["names=[x.split('==')[0].split('>=')[0] for x in rows]"]
   if 'nodes' in e:setup+=["nodes=set(g).union(n for ds in g.values() for n in ds)"]
   if 'ver(' in e:setup+=['def ver(text):','    return tuple(map(int,text.split(".")))']
  else:
   params='f, files, q';prefix='import tomllib\nfrom pathlib import Path\n';setup=["doc=tomllib.loads(Path(f).read_text(encoding='utf-8'))","p=doc.get('project',{})","b=doc.get('build-system',{})"]
   for j,p in enumerate(projects):
    f=f'project{j}/pyproject.toml';args.append((f,paths[j],q[j]));files.append(dict(name=f,code=toml({'project':p,'build-system':{'build-backend':'setuptools.build_meta','requires':['setuptools','wheel']}} if j==0 else {'project':p})))
  expr=e.replace('~','\n') if '~' in e or e.startswith('return ') else 'return '+e
  header=prefix+'\ndef hisob('+params+'):\n';solution=header+indent('\n'.join(setup+[expr]),'    ')+'\n'
  from tempfile import TemporaryDirectory
  import os
  with TemporaryDirectory() as temp:
   cwd=os.getcwd();os.chdir(temp)
   try:
    for f in files:
     path=Path(f['name']);path.parent.mkdir(exist_ok=True,parents=True);path.write_text(f['code'])
    ns={};exec(solution,ns);tests=[dict(call='hisob'+repr(a),expect=repr(ns['hisob'](*a))) for a in args]
   finally:os.chdir(cwd)
  bank.append(dict(id=f'practice30-{topic}-p{i:02}',topic=topic,kind='func',name='hisob',collection='practice30',lv=1+(i-1)//10,title=title,prompt=escape(intro[topic]+prompt),solution=solution,starter=header+'    pass\n',files=files,tests=tests,hint=None))
(ROOT/'bank.json').write_text(json.dumps(bank,ensure_ascii=False,indent=2))
for t in bank:
 if len({x['expect'] for x in t['tests']})==1:print(t['id'])
