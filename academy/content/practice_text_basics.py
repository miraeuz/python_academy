"""2.11. String traversal without slicing or advanced string methods."""
from html import escape
from textwrap import indent

TASKS = []
def lab(title, args, goal, body, cases):
    n=len(TASKS)+1
    sig=f'def yechim({args}):'
    TASKS.append(dict(id=f'practice30-2.11-s{n:02}',topic='2.11',kind='func',name='yechim',
        collection='practice30',lv=1+(n-1)//10,title=title,prompt=escape(goal)+' <code>'+escape(sig[4:-1])+'</code>.',
        starter=sig+'\n    pass\n',solution=sig+'\n'+indent(body.replace('~','\n'),'    ')+'\n',
        files=[],hint=None,tests=[dict(call='yechim('+', '.join(map(repr,v))+')',expect=repr(y)) for v,y in cases]))
def one(title,goal,body,cases):
    lab(title,'s',goal,body,[((s,),y) for s,y in cases])

one('Peshlavhadagi kataklar','Yozuvdagi Python belgilarini sanang. Har bir boʻshliq ham bitta katak egallaydi.','return len(s)',[('',0),('A B',3),('🙂',1),('  ',2)])
one('Yoʻnalish bosh harfi','Boʻsh boʻlmagan yoʻnalish kodining birinchi belgisini qaytaring.','return s[0]',[('N12','N'),('0','0'),(' X',' '),('🔵A','🔵')])
one('Chiptaning nazorat belgisi','Boʻsh boʻlmagan chiptaning oxirgi belgisini qaytaring.','return s[-1]',[('A07','7'),('Z','Z'),('ID ',' '),('P✓','✓')])
lab('Ekrandagi k-katak','s, k','1 dan sanalgan k-katakdagi belgini qaytaring. 1 ≤ k ≤ len(s).','return s[k-1]',[(('ABC',1),'A'),(('ABC',3),'C'),(('A B',2),' '),(('007',2),'0')])
lab('Xabarda kalit bormi','s, kalit','Kalit satr xabarda ketma-ket uchrasa True. Python in qoidasi boʻyicha boʻsh kalit ham topiladi.','return kalit in s',[(('DARS','AR'),True),(('DARS','AS'),False),(('',''),True),(('Ali','ali'),False)])
one('Ajratkichli karta','Satrda oddiy boʻshliq belgisi borligini aniqlang. Tab belgisi boshqa belgi.','return " " in s',[('A B',True),('A\tB',False),('',False),(' ',True)])
lab('Chipta eni yetadimi','s, limit','Yozuv uzunligi manfiy boʻlmagan limitdan oshmasa True qaytaring.','return len(s)<=limit',[(('',0),True),(('AB',1),False),(('🙂',1),True),(('A B',2),False)])
one('Ikki cheti bir xilmi','Boʻsh boʻlmagan satrning birinchi va oxirgi belgisi aynan bir xilmi?','return s[0]==s[-1]',[('A',True),('aba',True),('Abba',False),(' A',False)])
lab('Oxirdan joy raqami','s, k','Oxirdan 1 asosda k-belgini qaytaring. k har doim mavjud oʻrinni bildiradi.','return s[-k]',[(('ABCD',1),'D'),(('ABCD',4),'A'),(('0',1),'0'),(('A B',2),' ')])
one('Tirnoq ichidagi nom','Satrni ikkita oddiy qoʻshtirnoq orasiga joylang. Ichki belgilar saqlansin.',"""return '"' + s + '"'""",[('Ali','"Ali"'),('','""'),("O'rik",'"O\'rik"'),(' A ','" A "')])
lab('Mavjud indeks yoki None','s, i','Indeks Python qoidasi boʻyicha mavjud boʻlsa belgini, aks holda None qaytaring. Manfiy indeks ham mumkin.','return s[i] if -len(s)<=i<len(s) else None',[(('AB',-2),'A'),(('AB',2),None),(('',0),None),(('AB',-3),None),(('AB',1),'B')])
one('Ajratilgan xabarning foydali uzunligi','Satrda oddiy boʻshliqdan boshqa nechta belgi bor?','n=0~for c in s:~    if c!=" ": n+=1~return n',[(' a b ',2),('',0),('   ',0),('a\tb',3)])
lab('Harflar kassasi','s, belgi','Bitta belgi berilgan. U satrda aynan necha marta uchraydi?','n=0~for c in s:~    if c==belgi: n+=1~return n',[(('AbaA','A'),2),(('','a'),0),(('000','0'),3),((' A ',' '),2)])
one('Ovozli signal yozuvi','Faqat a,e,i,o,u va ularning bosh harflarini unli deb olib, satrdagi unlilarni tartibida qaytaring.','out=""~for c in s:~    if c in "aeiouAEIOU": out+=c~return out',[('Mirae','iae'),('SQL',''),('Oq UY','OU'),('','')])
one('Telefon yozuvidagi ortiqcha belgilar','Satrda faqat ASCII 0..9 raqamlarini dastlabki tartibda qoldiring.','out=""~for c in s:~    if c in "0123456789": out+=c~return out',[('+998 (01)','99801'),('A',''),('0-0','00'),('١2','2')])
lab('Qidiruvning birinchi manzili','s, belgi','Bir belgining ilk uchragan 0 asosli indeksini qaytaring. Uchramasa −1.','for i in range(len(s)):~    if s[i]==belgi: return i~return -1',[(('ABBA','B'),1),(('','X'),-1),(('001','0'),0),(('Ali','a'),-1)])
lab('Oynadagi belgi almashinuvi','s, eski, yangi','eski va yangi bittadan belgi. Har bir eski belgi oʻrniga yangi belgini yozib, yangi satr qaytaring.','out=""~for c in s:~    out+=yangi if c==eski else c~return out',[(('A-B-C','-','/'),'A/B/C'),(('','a','b'),''),(('AAA','A','0'),'000'),(('bob','B','x'),'bob')])
one('Teng ikkiga ajraladigan kod','Kodning uzunligi musbat va juft boʻlsa True qaytaring.','return len(s)>0 and len(s)%2==0',[('',False),('X',False),(' A',True),('ABC',False)])
one('Shtrixdagi qoʻshni takrorlar','Yonma-yon teng belgilar juftlarini sanang. AAA ichida ikkita shunday juft bor.','n=0~for i in range(1,len(s)):~    if s[i]==s[i-1]: n+=1~return n',[('AAA',2),('ABBAA',2),('',0),('Aa',0)])
one('Buklama kartaning markazi','Toq uzunlikda markazdagi belgini, juft uzunlikda markazdagi ikkita belgini tartibda qaytaring. Boʻsh satr uchun boʻsh satr.','if not s: return ""~k=len(s)//2~return s[k] if len(s)%2 else s[k-1]+s[k]',[('', ''),('A','A'),('0123','12'),('abcde','c')])
one('UTF-8 uzatish xarajati','UTF-8 kodlashda baytlar soni Python belgilar sonidan qanchaga ortishini hisoblang. Baytlar soni len(s.encode("utf-8")) bilan olinadi.','return len(s.encode("utf-8"))-len(s)',[('ABC',0),('é',1),('🙂',3),('Aé🙂',4)])
lab('Tahrir qilingan bitta katak','s, i, belgi','0 asosli i mavjud boʻlsa, faqat shu oʻringa bitta yangi belgini qoʻyib yangi satr tuzing. Notoʻgʻri indeksda asl satrni qaytaring.','out=""~for k in range(len(s)):~    out+=belgi if k==i else s[k]~return out',[(('ABBA',1,'X'),'AXBA'),(('A',-1,'Z'),'A'),(('',0,'X'),''),(('ABC',2,'!'),'AB!')])
one('Oraliq bekatlarni siqish','Har bir ketma-ket teng belgilar guruhidan faqat birinchisini qoldiring.','out=""~for c in s:~    if not out or c!=out[-1]: out+=c~return out',[('AAABBA','ABA'),('', ''),('A  B','A B'),('aAa','aAa')])
one('Eng uzun uzilmagan signal','Bir xil belgining eng uzun ketma-ket takrori uzunligini qaytaring. Boʻsh satr uchun 0.','run=best=0~prev=None~for c in s:~    run=run+1 if c==prev else 1~    best=max(run,best)~    prev=c~return best',[('ABBBCC',3),('',0),('X',1),('AABBBAAAA',4)])
one('Soʻz boshlanishini sanash','Ajratkich faqat oddiy boʻshliq. Boʻsh boʻlmagan soʻzlar nechta? Ketma-ket boʻshliqlar yangi soʻz yaratmaydi.','n=0~for i in range(len(s)):~    if s[i]!=" " and (i==0 or s[i-1]==" "): n+=1~return n',[(' bir  ikki ',2),('',0),('   ',0),('A\tB',1)])
one('Qaytish yoʻli simmetriyasi','Satr ikki tomondan bir xil oʻqilsa True qaytaring. Barcha belgilar, shu jumladan boʻshliqlar ham hisobga olinadi.','for i in range(len(s)//2):~    if s[i]!=s[-1-i]: return False~return True',[('',True),('X',True),('AB BA',True),('Aba',False)])
lab('Ikki yozuvdagi ilk tafovut','a, b','Birinchi farqli belgining 0 asosli indeksini qaytaring. Bir satr ikkinchisining boshi boʻlsa, qisqa satr uzunligini bering. Teng boʻlsa None.','for i in range(min(len(a),len(b))):~    if a[i]!=b[i]: return i~return None if a==b else min(len(a),len(b))',[(('AB','AB'),None),(('','A'),0),(('001','009'),2),(('Park','Par'),3)])
lab('Ikkita satrni navbatlab oʻqish','a, b','Avval a dan, keyin b dan bittadan belgi olib davom eting. Biri tugaganda ikkinchisidagi qolgan belgilarni ham qoʻshing.','out=""~for i in range(max(len(a),len(b))):~    if i<len(a): out+=a[i]~    if i<len(b): out+=b[i]~return out',[(('ABC','12'),'A1B2C'),(('','XYZ'),'XYZ'),(('A',''),'A'),(('🙂B','xy'),'🙂xBy')])
lab('Bir-birini qoplagan belgilar','s, a, b','a va b bittadan belgi. s ichida ketma-ket a va b kelgan boshlanish oʻrinlari sonini toping. Juftlar ustma-ust kelishi mumkin.','n=0~for i in range(len(s)-1):~    if s[i]==a and s[i+1]==b: n+=1~return n',[(('AAAA','A','A'),3),(('ABAB','A','B'),2),(('A','A','A'),0),(('baBA','b','a'),1)])
one('Peshlavhaning UTF-8 hisoboti','(belgilar soni, UTF-8 baytlari soni, birinchi koʻp baytli belgining 0 asosli indeksi) kortejini qaytaring. Koʻp baytli belgi boʻlmasa indeks None.','birinchi=None~for i in range(len(s)):~    if len(s[i].encode("utf-8"))>1:~        birinchi=i~        break~return len(s),len(s.encode("utf-8")),birinchi',[('',(0,0,None)),('ABC',(3,3,None)),('A🙂B',(3,6,1)),('éé',(2,4,0))])
