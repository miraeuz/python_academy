from pathlib import Path
from html import escape
from textwrap import indent
import json
ROOT=Path(__file__).parent
records=[[('A',2)],[],[('A',3),('B',0),('A',-5),('A',-5),('A',4),('B',0)],[('Q',-2),('A',0),('Q',2)],[('B',1),('B',1),('C',3),('B',2)]]
texts=['Salom','', 'Ali\nAli\nOK','O‘zbek tili\nÖ',' $kod\n']
def fixture(n,s):return dict(name=n,code=s)
storage=fixture('yozuvlar.py',f"""import pickle
import shelve
from pathlib import Path
class FaylLugati(dict):
    def __init__(self, f):
        self.path = Path(f)
        super().__init__(pickle.loads(self.path.read_bytes()) if self.path.exists() else ())
    def sync(self):
        self.path.write_bytes(pickle.dumps(dict(self)))
    def close(self):
        self.sync()

def tokcha(f):
    return shelve.Shelf(FaylLugati(f))
for i,rows in enumerate({records!r}):
    Path(f'r{{i}}.bin').write_bytes(pickle.dumps(rows))
""")
runner=fixture('ijro.py',"""from subprocess import CompletedProcess, TimeoutExpired
def sinov(i,fun):
    data=[(0,'OK 3\\nf.txt\\n',''),(2,'','WARN x\\n'),(1,'2\\n2\\nx=1\\nWARN x','WARN x\\nWARN x'),(-1,'  ','err'),(0,'WARN a\\n7\\nOK\\nx=3','WARN a')]
    calls=[]
    def run(args,**kw):
        calls.append((list(args),kw.copy()))
        code,out,err=data[(i+len(calls)-1)%len(data)]
        if i==3 and kw.get('timeout')==2: raise TimeoutExpired(args,2)
        return CompletedProcess(args,code,out,err)
    return fun(['hisobot','a b',str(i)],'x y'+str(i),run), calls
""")
def body(expr):
    return expr.replace('~','\n') if '~' in expr else 'return '+expr
def entries():
    for p in sorted(ROOT.glob('*.txt')):
        for i,row in enumerate(p.read_text().splitlines(),1):
            title,prompt,*cols=row.split('|');e=cols[-1];topic=p.stem;files=[]
            if topic=='10.11':
                pre='from string import Template';params='s, d';intro='s — shablon, d — qiymatlar lug‘ati. ';b='t = Template(s)\n'+body(e)
            elif topic=='10.12':
                pre='import argparse';params='a';intro='a — sys.argv ko‘rinishidagi ro‘yxat; birinchi satr dastur nomi. '
                b=body(e) if i<=20 else "p = argparse.ArgumentParser(prog=a[0])\n"+cols[-2].replace('~','\n')+"\nv = p.parse_args(a[1:])\nreturn "+e
            elif topic=='10.13':
                pre='from ijro import sinov\nfrom subprocess import TimeoutExpired';params='args, matn, run';files=[runner]
                intro='run — subprocess.run o‘rnidagi sinov funksiyasi. args buyruq va argumentlar ro‘yxati. Har chaqiruvda capture_output=True, text=True bering. Faqat shartda ko‘rsatilgan qo‘shimcha parametrlarni yuboring. '
                call='run(args, capture_output=True, text=True';b='r = '+call+')\n'+body(e)
                if i>=21:
                    mode=cols[0];extra={'TIME':', timeout=3','INPUT':', input=matn','CWD':', cwd=matn','EXCEPT':', timeout=2'}.get(mode,'')
                    first=call.replace('run(args,','run(args+[matn],') if mode=='ARG' else call
                    b='r = '+first+extra+')\n'
                    if mode=='EXCEPT':b='try:\n'+indent(b,'    ')+"except TimeoutExpired:\n    return 'vaqt'\n"
                    if mode=='RETRY':b+='if r.returncode==1:\n    r = '+call+')\n'
                    if mode=='SUMMARY':b+="if r.returncode==0:\n    r = run(args+['--summary'], capture_output=True, text=True)\n"
                    if mode=='PIPE':b+="if r.returncode==0:\n    r = run(['hisobot','--read'], capture_output=True, text=True, input=r.stdout)\n"
                    if mode=='FILE':b+="name = next((x for x in r.stdout.splitlines() if x.endswith('.txt')), None)\nif r.returncode or not name: return None\nr = run(['hisobot',name], capture_output=True, text=True)\n"
                    if mode=='LOG':b+="first = r.returncode\nr = run(args+['--save' if first==0 else '--log'], capture_output=True, text=True)\n"
                    b+='return '+e
            elif topic=='10.19':
                pre='from pathlib import Path\nfrom hashlib import sha256, sha512, shake_128, shake_256, blake2b';params='f, k';files=[fixture(f't{j}.txt',x) for j,x in enumerate(texts)]
                intro='f — UTF-8 matn fayli yo‘li, k — qo‘shimcha matn. Hex natija odatda kichik harfda. '
                b="b = Path(f).read_bytes()\ns = b.decode('utf-8')\n"+body(e)
                if e=='STREAM':b="h = sha256()\nwith open(f,'rb') as stream:\n    while chunk := stream.read(3):\n        h.update(chunk)\nreturn h.hexdigest()"
            else:
                pre='import pickle\nfrom yozuvlar import tokcha';params='f, q, manzil';files=[storage]
                intro='f — ilova yaratgan ishonchli pickle fayli, ichida (nom, butun son) juftliklari ro‘yxati bor. q — tanlash nomi. '
                b="with open(f,'rb') as stream:\n    a = pickle.load(stream)\n"
                if i>=21:
                    intro+='manzil — yangi tokcha yo‘li. with tokcha(manzil) as db orqali oching, natijani saqlab yoping va None qaytaring. '
                    b+="with tokcha(manzil) as db:\n    db.update("+e+")"
                elif i>=11:
                    intro+='manzil — natija fayli yo‘li. Pickle formatida yozib None qaytaring. ';b+="with open(manzil,'wb') as stream:\n    pickle.dump("+e+",stream)"
                else:b+='return '+e
            h=pre+'\n\ndef hisob('+params+'):\n'
            yield dict(id=f'practice30-{topic}-u{i:02}',topic=topic,kind='func',name='hisob',collection='practice30',lv=1+(i-1)//10,title=title,prompt=escape(intro+prompt),solution=h+indent(b,'    ')+'\n',starter=h+'    pass\n',files=files,hint=None)
def load():
    cases=json.loads((ROOT/'cases.json').read_text())
    return [dict(t,tests=cases[t['id']]) for t in entries()]
