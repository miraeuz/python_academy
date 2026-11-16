"""14.8: real UTF-8 file fixtures and independently specified expected results."""
from html import escape
from textwrap import indent

TASKS = []
TEXT = ["Ali\nGul\nAli\n", "", "  salom  \n\nx", "Oʻzbek tili\nIT"]
NUM = ["4\n-2\n4\n0\n", "", "7", "-3\n-2\n-1\n"]
LOG = ["A 4\nB 2\nA -1\n", "", "C 0", "B 5\nA 5\nB -5\nA 2"]
LINES = "with open(nom, encoding='utf-8') as f:\n    rows=f.read().splitlines()\n"

def add(title, prompt, files, body, expected, prefix=LINES):
    i = len(TASKS)+1
    names = ['bir.txt','ikki.txt','uch.txt','tort.txt']
    TASKS.append(dict(id=f'practice30-14.8-g{i:02}', topic='14.8', kind='func',
        collection='practice30', lv=1+(i-1)//10, name='yechim', title=title,
        prompt='<code>yechim(nom)</code>. '+escape('nom — berilgan UTF-8 faylning nomi. '+prompt),
        starter='def yechim(nom):\n    pass\n',hint=None,
        files=[dict(name=n,code=v) for n,v in zip(names,files,strict=True)],
        solution='def yechim(nom):\n'+indent(prefix+body.replace('~','\n'),'    '),
        tests=[dict(call=f'yechim({n!r})',expect=repr(e)) for n,e in zip(names,expected,strict=True)]))

add('Navbatchi jurnali','Birinchi satrni qator oxiri belgisiz qaytaring. Boʻsh faylda None.',TEXT,'return rows[0] if rows else None',['Ali',None,'  salom  ','Oʻzbek tili'])
add('Oxirgi xabarnoma','Oxirgi satrni qator oxiri belgisiz qaytaring. Boʻsh faylda None.',TEXT,'return rows[-1] if rows else None',['Ali',None,'x','IT'])
add('Nechta yozuv bor','Qatorlarni, shu jumladan boʻsh qatorlarni sanang. Oxirgi satr tugatuvchisi qoʻshimcha qator ochmaydi.',TEXT,'return len(rows)',[3,0,3,2])
add('Xatning asl nusxasi','Fayl matnini barcha boʻshliqlar va satr oxirlari bilan qaytaring.',TEXT,"with open(nom, encoding='utf-8') as f: return f.read()",TEXT,prefix='')
add('Yozuvdagi belgilar','Satr oxirlarini hisoblamasdan barcha belgilarni, boʻshliqlarni ham qoʻshib sanang.',TEXT,'return sum(map(len,rows))',[9,0,10,13])
add('Lugʻatdagi soʻzlar','Boʻshliq belgilari bilan ajratilgan soʻzlarni fayldagi tartibda roʻyxat qilib bering.',TEXT,"return ' '.join(rows).split()",[['Ali','Gul','Ali'],[],['salom','x'],['Oʻzbek','tili','IT']])
add('Bir qatorli manzil','Har satrning chetlarini tozalab, boʻsh qolganlarini tashlang. Qolganlarini vergul va bitta boʻshliq bilan ulang.',TEXT,"return ', '.join(r.strip() for r in rows if r.strip())",['Ali, Gul, Ali','','salom, x','Oʻzbek tili, IT'])
add('Kunlik pul harakati','Har satrda bitta butun son. Hammasining yigʻindisini qaytaring.',NUM,'return sum(map(int,rows))',[6,0,7,-6])
add('Eng past harorat fayli','Har satrdagi butun haroratlardan minimumni qaytaring. Boʻsh faylda None.',NUM,'return min(map(int,rows),default=None)',[-2,None,7,-3])
add('Satr oxiri belgisi','Fayl yangi satr belgisi bilan tugasa True, aks holda False qaytaring.',TEXT,"with open(nom, encoding='utf-8') as f: return f.read().endswith('\\n')",[True,False,False,False],prefix='')

add('Ismlarni takrorsiz chiqarish','Satrlarni oʻzgartirmasdan birinchi uchrash tartibida bittadan qaytaring. Boʻsh qator ham qiymat.',TEXT,'return list(dict.fromkeys(rows))',[['Ali','Gul'],[],['  salom  ','','x'],['Oʻzbek tili','IT']])
add('Format tuzatish roʻyxati','Chetida boʻsh joyi bor yoki boʻsh satrlar raqamini 1 dan boshlab qaytaring.',TEXT,'return [i for i,r in enumerate(rows,1) if not r or r!=r.strip()]',[[],[],[1,2],[]])
add('Uzun sarlavha indeksi','Chetlar tozalangach eng uzun satrning 1 asosli raqamini bering. Tenglikda birinchisini, boʻsh faylda 0 ni tanlang.',TEXT,'return max(range(1,len(rows)+1),key=lambda i:len(rows[i-1].strip()),default=0)',[1,0,1,1])
add('Harorat keskinligi','Ketma-ket ikki oʻlchov orasidagi eng katta mutlaq farqni qaytaring. Ikki oʻlchov yetishmasa 0.',NUM,'v=list(map(int,rows))~return max((abs(x-y) for x,y in zip(v,v[1:])),default=0)',[6,0,0,1])
add('Balansning birinchi minusi','Noldan boshlang va satrlardagi sonlarni ketma-ket qoʻshing. Balans ilk bor manfiy boʻlgan qator raqamini, bunday qator boʻlmasa 0 qaytaring.',NUM,'bal=0~for i,r in enumerate(rows,1):~    bal+=int(r)~    if bal<0: return i~return 0',[0,0,0,1])
add('Ikkinchi turli oʻlchov','Turli butun qiymatlar orasidan kattaligi boʻyicha ikkinchisini qaytaring. Yetarli qiymat boʻlmasa None.',NUM,'v=sorted(set(map(int,rows)))~return v[-2] if len(v)>1 else None',[0,None,None,-2])
add('Abzas chegaralari','Boʻsh yoki faqat boʻshliqdan iborat qator abzaslarni ajratadi. Har bir boʻsh boʻlmagan abzas nechta qatordan iboratligini roʻyxat qilib bering.',TEXT,"out=[]; n=0~for r in rows+['']:~    if r.strip(): n+=1~    elif n: out.append(n); n=0~return out",[[3],[],[1,1],[2]])
add('Xatolik manzillari','Har satr bitta butun son boʻlishi kerak. int bilan oʻqilmagan satr raqamlari va asl matnlarini [raqam,matn] juftlarida bering.','12\nx\n\n4||-5|?\n2.3'.split('|'),'out=[]~for i,r in enumerate(rows,1):~    try: int(r)~    except ValueError: out.append([i,r])~return out',[[[2,'x'],[3,'']],[],[],[[1,'?'],[2,'2.3']]])
add('Teskari satr raqamlari','Satrlarni teskari tartibda [asl qator raqami, matn] juftlari sifatida bering. Raqamlar 1 dan boshlanadi.',TEXT,'return [[i,rows[i-1]] for i in range(len(rows),0,-1)]',[[[3,'Ali'],[2,'Gul'],[1,'Ali']],[],[[3,'x'],[2,''],[1,'  salom  ']],[[2,'IT'],[1,'Oʻzbek tili']]])
add('Oxirgi inventar yozuvi','Har satrda kod va butun son bor. Har kodning eng oxirgi qiymatini lugʻatda qaytaring.',LOG,'d={}~for r in rows:~    k,v=r.split(); d[k]=int(v)~return d',[{'A':-1,'B':2},{},{'C':0},{'B':-5,'A':2}])

add('Hisoblar boʻyicha aylanma','Har satrda hisob kodi va butun oʻzgarish bor. Har hisob uchun yigʻindini topib, [kod,jami] juftlarini jami kamayishi boʻyicha, tenglikda kod oʻsishi boʻyicha saralang.',LOG,'d={}~for r in rows:~    k,v=r.split(); d[k]=d.get(k,0)+int(v)~return [[k,d[k]] for k in sorted(d,key=lambda k:(-d[k],k))]',[[['A',3],['B',2]],[],[['C',0]],[['A',7],['B',0]]])
add('Xarajat uchun eng katta zaxira','Balans manfiyga tushmasligi uchun fayldagi oʻzgarishlardan oldin eng kam qancha mablagʻ kerak?',NUM,'bal=low=0~for r in rows:~    bal+=int(r); low=min(low,bal)~return -low',[0,0,0,6])
add('Fayldagi oʻsish davri','Sonlar qatʼiy oʻsib boradigan eng uzun uzluksiz qatorlar oraligʻini [bosh,oxir] shaklida, 1 asosda bering. Tenglikda ertaroq boshlanganini, boʻsh faylda [] qaytaring.',NUM,'v=list(map(int,rows)); start=0; best=[]~for i,x in enumerate(v):~    if i and x<=v[i-1]: start=i~    if not best or i-start>best[1]-best[0]: best=[start+1,i+1]~return best',[[2,3],[],[1,1],[1,3]])
add('Takroriy yozuvlar manzili','Aynan bir xil matnli qatorlar ikki yoki koʻproq uchrasa, matnni uning barcha 1 asosli qator raqamlariga bogʻlovchi lugʻatni qaytaring.',TEXT,'d={}~for i,r in enumerate(rows,1): d.setdefault(r,[]).append(i)~return {k:v for k,v in d.items() if len(v)>1}',[{'Ali':[1,3]},{},{},{}])
add('Kvitansiyalarni solishtirish','Har satrda kod va butun summa bor. Bir kodning birinchi va oxirgi summasi farq qilsa [kod, oxirgi minus birinchi] chiqaring. Kod boʻyicha saralang.',LOG,'first={}; last={}~for r in rows:~    k,v=r.split(); last[k]=int(v); first.setdefault(k,int(v))~return [[k,last[k]-first[k]] for k in sorted(last) if first[k]!=last[k]]',[[['A',-5]],[],[],[['A',-3],['B',-10]]])
add('Xabarni davom ettirish','Boʻshliq bilan boshlangan qator oldingi xabarning davomi. Chetlarini tozalab bitta boʻshliq bilan ulang. Oldingi xabar boʻlmasa davom qatorini tashlang. Oddiy qator yangi xabar boshlaydi.', ['Reys\n kechikdi\nChipta','  ortiqcha\nSalom','','A\n B\n C'],'out=[]~for r in rows:~    if r.startswith(" "):~        if out: out[-1]+=" "+r.strip()~    else: out.append(r)~return out',[['Reys kechikdi','Chipta'],['Salom'],[],['A B C']])
add('Tugallanmagan smenalar','Har qator KIR ism yoki CHIQ ism. KIR ismni faol qiladi, CHIQ faol roʻyxatdan olib tashlaydi. Faol boʻlmagan ismning chiqishini xato deb sanang. [saralangan faol ismlar,xatolar] qaytaring.', ['KIR Ali\nKIR Gul\nCHIQ Ali','','CHIQ Z\nCHIQ Z','KIR B\nKIR B\nCHIQ B'],'active=set(); bad=0~for r in rows:~    op,k=r.split()~    if op=="KIR": active.add(k)~    elif k in active: active.remove(k)~    else: bad+=1~return [sorted(active),bad]',[[['Gul'],0],[[],0],[[],2],[[],0]])
add('Arxivdagi oraliqlar','Har qator manfiy boʻlmagan butun sahifa raqami. Takrorlarni olib tashlab, ketma-ket raqamlarni [birinchi,oxirgi] oraliqlarga guruhlang. Oraliqlar oʻsish tartibida boʻlsin.', ['4\n2\n3\n7\n2','','0','8\n6\n4'],'out=[]~for x in sorted(set(map(int,rows))):~    if out and x==out[-1][1]+1: out[-1][1]=x~    else: out.append([x,x])~return out',[[[2,4],[7,7]],[],[[0,0]],[[4,4],[6,6],[8,8]]])
add('Tozalangan nusxa yozish','Har satr chetini tozalang, boʻshlarini tashlang. Qolganlarini nom + ".clean" nomli UTF-8 faylga yozing. Har yozuv yangi satr bilan tugasin. Faylni qayta ochib yozilgan matnni qaytaring.',TEXT,'dest=nom+".clean"~with open(dest,"w",encoding="utf-8") as f:~    for r in rows:~        if r.strip(): f.write(r.strip()+"\\n")~with open(dest,encoding="utf-8") as f: return f.read()',['Ali\nGul\nAli\n','','salom\nx\n','Oʻzbek tili\nIT\n'])
add('Yetkazma jurnali nazorati','Har satr KOD MIQDOR shaklida, miqdor musbat butun boʻlsin. Birinchi yaroqli yozuv kod uchun qabul qilinadi. Keyingi yaroqli takrorlar tashlanadi. [jami qabul qilingan miqdor, xato qatorlar soni, yaroqli takrorlar soni] qaytaring.', ['A 3\nB 2\nA 9\n?','','A x\nA 4\nA 0','B 3\nB 4\nB 2'],'seen=set(); total=bad=dup=0~for r in rows:~    try: k,s=r.split(); n=int(s)~    except ValueError: bad+=1; continue~    if n<=0: bad+=1~    elif k in seen: dup+=1~    else: seen.add(k); total+=n~return [total,bad,dup]',[[5,1,1],[0,0,0],[4,2,0],[3,0,2]])
