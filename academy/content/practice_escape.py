"""Escape sequences: use function returns to preserve whitespace exactly."""
from html import escape
TASKS = []
def lab(title, args, prompt, expr, cases):
    n=len(TASKS)+1
    sig=f'def yechim({args}):'
    TASKS.append(dict(id=f'practice30-2.16-e{n:02}',topic='2.16',kind='func',name='yechim',
        collection='practice30',lv=1+(n-1)//10,title=title,prompt=escape(prompt)+' <code>'+escape(sig[4:-1])+'</code>.',
        starter=sig+'\n    pass\n',solution=sig+'\n    return '+expr+'\n',hint=None,files=[],
        tests=[dict(call='yechim('+', '.join(map(repr,v))+')',expect=repr(y)) for v,y in cases]))
def one(title,prompt,expr,cases):
    lab(title,'s',prompt,expr,[((v,),y) for v,y in cases])
lab('Ikki satrli manzilnoma','a, b','Ikki matn orasiga bitta haqiqiy yangi qator qoʻying.',r'a+"\n"+b',[(('Ali','IT'),'Ali\nIT'),(('','B'),'\nB'),(('A',''),'A\n'),(('',''),'\n')])
lab('Jadvalning tab chegarasi','a, b','Ikki maydonni bitta tab bilan ulang.',r'a+"\t"+b',[(('A','B'),'A\tB'),(('01','2'),'01\t2'),(('',''),'\t'),(('A B','C'),'A B\tC')])
one('Qoʻshtirnoqli belgi','Matnni ikki tomondan oddiy qoʻshtirnoq bilan oʻrang. Ichki belgilarni saqlang.',r"""'"'+s+'"'""",[('A','"A"'),('','""'),("O'rik",'"O\'rik"'),('"','"""')])
lab('Papka va hujjat','papka, fayl','Ikki nom orasiga bitta teskari chiziq qoʻying.',r'papka+"\\"+fayl',[(('Dars','1.txt'),'Dars\\1.txt'),(('a','b'),'a\\b'),(('','X'),'\\X'),(('A',''),'A\\')])
one('Qator yakuni belgisi','Matn oxiriga bitta LF qoʻshing. Mavjud LF ham saqlansin.',r's+"\n"',[('A','A\n'),('','\n'),('X\n','X\n\n'),(' ',' \n')])
one('Chekinishning bir pogʻonasi','Matn boshiga bitta tab qoʻshing.',r'"\t"+s',[('A','\tA'),('','\t'),('\tX','\t\tX'),(' X','\t X')])
one('Bosma escape izohi','Matn oxiriga ikkita koʻrinadigan belgi qoʻshing: teskari chiziq va n harfi.',r's+r"\n"',[('A','A\\n'),('','\\n'),('\n','\n\\n'),('\\','\\\\n')])
one('Unicode yulduzli nishon','Matn boshiga qora yulduz U+2605 va bitta boʻshliq qoʻshing.',r'"\u2605 "+s',[('Ali','★ Ali'),('','★ '),('01','★ 01'),('★','★ ★')])
one('Xabardagi yangi qator soni','Faqat haqiqiy LF belgilarini sanang.',r's.count("\n")',[('A\nB',1),(r'A\nB',0),('\n\n',2),('',0)])
one('Tabli yozuvni aniqlash','Matnda haqiqiy tab boʻlsa True qaytaring.',r'"\t" in s',[('a\tb',True),(r'a\tb',False),('   ',False),('\t',True)])
one('Jurnalni bitta satrga joylash','Har bir haqiqiy LF ni bitta oddiy boʻshliqqa almashtiring. Qolganlari saqlansin.',r's.replace("\n"," ")',[('A\nB','A B'),('\n\n','  '),(r'A\nB',r'A\nB'),('','')])
one('Tabni toʻrtta joy bilan yozish','Har bir tab oʻrniga aynan toʻrtta boʻshliq qoʻying.','s.replace("\\t","    ")',[('A\tB','A    B'),('\t\t','        '),('A B','A B'),('', '')])
one('Windows yoʻlini oʻqish','Har bir teskari chiziqni oddiy / belgisiga almashtiring.',r's.replace("\\","/")',[(r'C:\new\test','C:/new/test'),('A','A'),('\\\\','//'),('a\\','a/')])
one('Matnli misolda tabni koʻrsatish','Haqiqiy tablarni koʻrinadigan teskari chiziq va t harfi bilan ifodalang.',r's.replace("\t",r"\t")',[('A\tB',r'A\tB'),(r'A\tB',r'A\tB'),('\t\t',r'\t\t'),('', '')])
one('Birinchi xatboshini ajratish','Birinchi haqiqiy LF gacha boʻlgan matnni qaytaring. LF yoʻq boʻlsa butun matnni bering.',r's.partition("\n")[0]',[('a\nb','a'),('\nA',''),('AB','AB'),(r'a\nb',r'a\nb')])
one('Satr oxiridagi faqat bitta LF','Oxirida LF boʻlsa faqat oxirgisini olib tashlang. Boshqa boʻshliq va tablarni saqlang.',r's[:-1] if s.endswith("\n") else s',[('A\n\n','A\n'),('A ','A '),('\t','\t'),('\n','')])
one('Jadvalda ustunlar soni','Bir yozuvdagi ustunlar tab bilan ajratilgan. Hatto boʻsh yozuv ham bitta ustun. Ustunlarni sanang.',r's.count("\t")+1',[('',1),('A\tB',2),('\t\t',3),(r'A\tB',1)])
lab('Ikki abzas oraligʻi','a, b','Ikki abzas matni orasiga ikkita LF qoʻying, shu bilan bitta boʻsh qator hosil boʻlsin.',r'a+"\n\n"+b',[(('A','B'),'A\n\nB'),(('',''),'\n\n'),(('Ali','IT'),'Ali\n\nIT'),(('A',''),'A\n\n')])
one('Tirnoqni himoyalash','Har bir oddiy qoʻshtirnoq oldiga bitta teskari chiziq kiriting.',r"""s.replace('"',r'\"')""",[('"x"',r'\"x\"'),('A','A'),('""',r'\"\"'),('', '')])
one('Qator boshidagi tablar','Birinchi boshqa belgigacha boʻlgan ketma-ket boshlangʻich tablar sonini qaytaring.',r'len(s)-len(s.lstrip("\t"))',[('\t\tX',2),(' \tX',0),('\t',1),('',0)])
one('Bir xil satr oxirlari','Avval CRLF juftligini bitta LF ga, keyin yolgʻiz CR ni LF ga almashtiring.',r's.replace("\r\n","\n").replace("\r","\n")',[('a\r\nb','a\nb'),('\r\r\n','\n\n'),('a\rb\n','a\nb\n'),(r'\r\n',r'\r\n')])
one('TSV yozuvini ochish','Yozuv oxiridagi bitta LF ni olib tashlang. Keyin haqiqiy tablar boʻyicha maydonlarga ajrating. Boʻsh maydonlar saqlansin.',r'(s[:-1] if s.endswith("\n") else s).split("\t")',[('A\tB\n',['A','B']),('\t\n',['','']),('A\t',['A','']),('',[''])])
one('Jurnaldagi belgilar hisoboti','(LF soni, tab soni, teskari chiziqlar soni) kortejini qaytaring.',r'(s.count("\n"),s.count("\t"),s.count("\\"))',[('',(0,0,0)),('\n\t\\',(1,1,1)),(r'\n\t',(0,0,2)),('\n\n\t',(2,1,0))])
one('Qator va katak manzili','Oxirgi LF dan keyingi matn uchun (1 asosli qator raqami, oxirgi qatordagi belgilar soni) qaytaring. Tab bitta belgi.',r'(s.count("\n")+1,len(s.rpartition("\n")[2]))',[('',(1,0)),('A\n',(2,0)),('A\n\tB',(2,2)),('🙂',(1,1))])
one('Faqat toʻliq boʻsh qatorlar','LF bilan ajratilgan qismlardan matni aynan boʻshlarini sanang. Oxirgi LF dan keyingi boʻsh qism ham sanaladi.','sum(line=="" for line in s.split("\\n"))',[('',1),('A\n\nB',1),('A\n',1),(' \n\t',0)])
one('Yoʻl satrini manba kodiga tayyorlash','Har teskari chiziqni ikkitalang, soʻng har oddiy qoʻshtirnoq oldiga teskari chiziq qoʻying. Tashqi tirnoq qoʻshmang.',r"""s.replace("\\","\\\\").replace('"',r'\"')""",[(r'A\B',r'A\\B'),('"',r'\"'),('\\'+'"','\\'*3+'"'),('', '')])
lab('Jadval qatori va sarlavha','ism, ball','Birinchi qator Ism va Ball, ikkinchi qator ism va ball satrlaridan iborat. Ustunlar orasida bitta tab, qatorlar orasida bitta LF. Oxirida LF boʻlmasin.',r'"Ism\tBall\n"+ism+"\t"+ball',[(('Ali','9'),'Ism\tBall\nAli\t9'),(('','0'),'Ism\tBall\n\t0'),(('A B','01'),'Ism\tBall\nA B\t01'),(('🙂',''),'Ism\tBall\n🙂\t')])
one('Uch turdagi qator oxiri','(CRLF juftlari, yolgʻiz CR, yolgʻiz LF) sonlarini bering. Har belgi faqat bitta toifaga kirsin.',r'(s.count("\r\n"),s.count("\r")-s.count("\r\n"),s.count("\n")-s.count("\r\n"))',[('\r\n',(1,0,0)),('\r\r\n\n',(1,1,1)),('abc',(0,0,0)),('\n\r',(0,1,1))])
one('Ekranda koʻrinadigan tab kengligi','Bitta satrda har oddiy belgi bitta ustun. Tab kursorni navbatdagi 4 ga karrali ustunga olib oʻtadi (0 dan hisoblang). Yakuniy kenglikni qaytaring. Satrda LF yoʻq.',r'len(s.expandtabs(4))',[('AB\tX',5),('\t\t',8),('ABCD\t',8),('',0)])
one('Jurnal yozuvini qayta oʻqiladigan qilish','Haqiqiy teskari chiziqni ikkitalang. LF ni koʻrinadigan teskari chiziq va n, tabni teskari chiziq va t bilan yozing. Qolgan belgilar saqlansin.',r's.replace("\\","\\\\").replace("\n",r"\n").replace("\t",r"\t")',[('A\nB',r'A\nB'),(r'A\nB',r'A\\nB'),('\t\\',r'\t\\'),('', '')])
