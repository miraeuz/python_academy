"""Original practical exercises. Each tuple includes independently specified expected results.
Never multiply tasks by substituting names/numbers to meet a quota.
"""
import json, subprocess, sys, pathlib
ROOT=pathlib.Path(__file__).resolve().parents[1]
TASKS=[]
def add(topic,title,prompt,solution,cases,lv=1):
 TASKS.append(dict(topic=topic,title=title,prompt=prompt,solution=solution,tests=[dict(stdin=i,expect=o) for i,o in cases],lv=lv))
add('2.2','Akademiya terminali','Kirish yoʻq. Ikki qatorda aynan <code>MIRAE ACADEMY</code> va <code>Python laboratoriyasi</code> matnlarini chiqaring.', 'print("MIRAE ACADEMY")\nprint("Python laboratoriyasi")',[('', 'MIRAE ACADEMY\nPython laboratoriyasi\n')])
add('2.2','Bir qatordagi yoʻnalishlar','Kirish yoʻq. Uchta yoʻnalishni aynan <code>Python | English | Math</code> koʻrinishida bir qatorda chiqaring. print() ning sep parametridan foydalanib koʻring.','print("Python", "English", "Math", sep=" | ")',[('','Python | English | Math\n')])
add('2.16','Fayl yoʻli yozuvi','Kirish yoʻq. Bir qatorda aynan <code>C:\\Mirae\\lessons</code> manzilini chiqaring.','print("C:\\\\Mirae\\\\lessons")',[('','C:\\Mirae\\lessons\n')])
add('3.1','Qutilash va ortiqcha dona','Ikki qatorda mahsulotlar soni n (0..10000), quti sigʻimi k (1..100) beriladi. Toʻliq qutilar soni va ortib qolgan donani bitta qatorda chiqaring.','n=int(input())\nk=int(input())\nprint(n//k,n%k)',[('23\n5\n','4 3\n'),('0\n7\n','0 0\n'),('20\n5\n','4 0\n')])
add('3.1','Avtobus buyurtmasi','Ikki qatorda yoʻlovchi n (0..10000) va oʻrinlar k (1..100) beriladi. Barchaga joy yetadigan eng kam avtobus sonini chiqaring.','n=int(input())\nk=int(input())\nprint((n+k-1)//k)',[('91\n45\n','3\n'),('0\n45\n','0\n'),('90\n45\n','2\n')])
add('3.1','Videoning vaqt belgisi','Sekundlar s (0..1000000) beriladi. Soat, qolgan daqiqa, qolgan sekundni boʻshliq bilan chiqaring.','s=int(input())\nprint(s//3600,s//60%60,s%60)',[('3661\n','1 1 1\n'),('59\n','0 0 59\n'),('7200\n','2 0 0\n')])
add('3.1','Chegirmali chek','Ikki qatorda narx p (0..1000000) va chegirma foizi d (0..100) beriladi. Yakuniy narxni ikki kasr xonasi bilan chiqaring.','p=int(input())\nd=int(input())\nprint(f"{p*(100-d)/100:.2f}")',[('12500\n15\n','10625.00\n'),('99\n50\n','49.50\n'),('300\n100\n','0.00\n')])
add('3.1','Ustaxona polining plitkalari','Uch qatorda uzunlik a, kenglik b (1..1000) va kvadrat plitka tomoni k (1..100) beriladi. Plitkalar kesilishi mumkin, qoldiqlar qayta ishlatilmaydi. Har yoʻnalishni toʻliq yopish uchun kerakli plitkalar sonini chiqaring.','a=int(input())\nb=int(input())\nk=int(input())\nprint(((a+k-1)//k)*((b+k-1)//k))',[('5\n4\n3\n','4\n'),('6\n6\n3\n','4\n'),('1\n1\n5\n','1\n')])
add('3.3','Ombor sigʻimi','Uch qatorda hozirgi dona, yangi dona va sigʻim beriladi (har biri 0..10000). Yangi yuk bilan sigʻimdan oshmasa True, aks holda False chiqaring.','a=int(input())\nb=int(input())\nc=int(input())\nprint(a+b<=c)',[('7\n3\n10\n','True\n'),('8\n4\n10\n','False\n'),('0\n0\n0\n','True\n')])
add('3.4','Laboratoriyaga ruxsat','Uch qatorda yosh (0..100), roʻyxatdan oʻtganlik (0/1), ota-ona ruxsati (0/1) beriladi. Roʻyxatdan oʻtgan va (yoshi kamida 16 yoki ruxsati bor) boʻlsa True chiqaring.','y=int(input())\nr=int(input())\np=int(input())\nprint(r==1 and (y>=16 or p==1))',[('15\n1\n1\n','True\n'),('18\n0\n1\n','False\n'),('16\n1\n0\n','True\n')])
add('2.12','Chipta tekshirish','Bitta qatorda kamida 4 belgili chipta kodi beriladi. Uning oxirgi 4 belgisini chiqaring.','s=input()\nprint(s[-4:])',[('UZ-2026-ABCD\n','ABCD\n'),('1234\n','1234\n'),('MIRAE-0007\n','0007\n')])
add('2.13','Kontaktni tozalash','Bitta qatorda email matni beriladi. Faqat chetidagi boʻshliqlarni olib, barcha harflarni kichik qilib chiqaring.','s=input()\nprint(s.strip().lower())',[('  ALI@EXAMPLE.UZ  \n','ali@example.uz\n'),('A@B.UZ\n','a@b.uz\n'),('x@y.uz\n','x@y.uz\n')])
add('2.13','Eʼlondagi telefon','Bitta qatorda telefon raqami beriladi. Undagi barcha boʻshliq va tirelarni olib tashlang; + belgisi saqlansin.','s=input()\nprint(s.replace(" ","").replace("-",""))',[('+998 90-123-45-67\n','+998901234567\n'),('123\n','123\n'),('90 - 00\n','9000\n')])
add('2.13','Fikrlar hisoboti','Bitta qatorda kichik harfli matn beriladi. Undagi <code>rahmat</code> boʻlagining ustma-ust tushmaydigan uchrashuvlari sonini chiqaring.','s=input()\nprint(s.count("rahmat"))',[('rahmat sizga rahmat\n','2\n'),('salom\n','0\n'),('rahmatrahmat\n','2\n')])
add('4.1','Teng hisob','Ikki qatorda jamoalar gollari (0..100) beriladi. Birinchi koʻp ursa A, ikkinchi koʻp ursa B, teng boʻlsa DURANG chiqaring.','a=int(input())\nb=int(input())\nif a>b: print("A")\nelif b>a: print("B")\nelse: print("DURANG")',[('2\n1\n','A\n'),('0\n0\n','DURANG\n'),('1\n3\n','B\n')])
add('4.1','Oylik balans','Daromad va xarajat ikki qatorda (0..10000000) beriladi. Daromad katta boʻlsa JAMGARMA, teng boʻlsa TENG, kichik boʻlsa QARZ chiqaring.','a=int(input())\nb=int(input())\nif a>b: print("JAMGARMA")\nelif a==b: print("TENG")\nelse: print("QARZ")',[('100\n80\n','JAMGARMA\n'),('0\n0\n','TENG\n'),('80\n100\n','QARZ\n')])
add('4.1','Bosqichli elektr tarifi','Sarflangan butun kWh n (0..10000) beriladi. Dastlabki 200 kWh uchun 450 soʻm, ortgan qismiga 900 soʻm. Umumiy toʻlovni chiqaring.','n=int(input())\nif n<=200: print(n*450)\nelse: print(200*450+(n-200)*900)',[('0\n','0\n'),('200\n','90000\n'),('201\n','90900\n')],2)
add('4.1','Turniket vaqti','Soat h (0..23) beriladi. Markaz 8:00 dan 20:00 gacha ochiq (20 kirmaydi). OCHIQ yoki YOPIQ chiqaring.','h=int(input())\nif 8<=h<20: print("OCHIQ")\nelse: print("YOPIQ")',[('8\n','OCHIQ\n'),('20\n','YOPIQ\n'),('0\n','YOPIQ\n')])
add('4.2','Uchburchak karkasi','Uch qatorda musbat butun uzunliklar (1..1000) beriladi. Uchburchak yasash mumkin boʻlsa HA, aks holda YOQ chiqaring.','a=int(input())\nb=int(input())\nc=int(input())\nif a+b>c and a+c>b and b+c>a: print("HA")\nelse: print("YOQ")',[('3\n4\n5\n','HA\n'),('1\n2\n3\n','YOQ\n'),('2\n2\n2\n','HA\n')],2)
add('4.4','Jamgʻarma kunlari','Birinchi qatorda n (1..100), keyingi n qatorda kunlik jamgʻarma (0..100000) beriladi. Jami pulni chiqaring.','n=int(input())\nt=0\nfor _ in range(n): t+=int(input())\nprint(t)',[('3\n10\n0\n20\n','30\n'),('1\n0\n','0\n'),('2\n5\n5\n','10\n')])
add('4.4','Issiqxonadagi ogohlantirish','Birinchi qatorda n (1..100), keyingi n qatorda harorat (-50..60) beriladi. 18 dan past yoki 30 dan yuqori oʻlchovlar sonini chiqaring.','n=int(input())\nc=0\nfor _ in range(n):\n t=int(input())\n if t<18 or t>30: c+=1\nprint(c)',[('4\n17\n18\n30\n31\n','2\n'),('1\n25\n','0\n'),('2\n-10\n50\n','2\n')])
add('4.4','Ketma-ket faol kunlar','n (1..100) va keyingi n qatorda 0 yoki 1 beriladi. 1 — faol kun. Eng uzun ketma-ket faol kunlar sonini chiqaring.','n=int(input())\nbest=0\nrun=0\nfor _ in range(n):\n if int(input())==1: run+=1\n else: run=0\n if run>best: best=run\nprint(best)',[('5\n1\n1\n0\n1\n1\n','2\n'),('1\n0\n','0\n'),('3\n1\n1\n1\n','3\n')],2)
add('4.4','Birinchi rekord kun','n (1..100), keyingi n qatorda savdo (0..1000000) beriladi. Eng katta savdo qayd etilgan birinchi kun raqamini chiqaring; kunlar 1 dan boshlanadi.','n=int(input())\nbest=-1\nday=0\nfor i in range(n):\n x=int(input())\n if x>best: best=x; day=i+1\nprint(day)',[('4\n5\n9\n9\n2\n','2\n'),('1\n0\n','1\n'),('3\n1\n2\n3\n','3\n')],2)
add('4.6','Jamgʻarma maqsadi','Ikki qatorda maqsad (1..100000) va kunlik toʻlov (1..1000) beriladi. while orqali maqsadga yetish uchun eng kam kunni toping.','target=int(input())\ndaily=int(input())\ns=0\nd=0\nwhile s<target: s+=daily; d+=1\nprint(d)',[('10\n3\n','4\n'),('9\n3\n','3\n'),('1\n10\n','1\n')])
add('4.6','Raqamlar nazorat yigʻindisi','Manfiy boʻlmagan n (0..1000000000) beriladi. Uning oʻnlik raqamlari yigʻindisini chiqaring.','n=int(input())\ns=0\nwhile n: s+=n%10; n//=10\nprint(s)',[('902\n','11\n'),('0\n','0\n'),('999\n','27\n')])
add('4.6','Qadoq hajmini ikkiga oshirish','Buyurtma n (1..1000000) beriladi. Qadoq sigʻimlari 1,2,4,8,... . n donani sigʻdiradigan eng kichik sigʻimni chiqaring.','n=int(input())\nk=1\nwhile k<n: k*=2\nprint(k)',[('9\n','16\n'),('8\n','8\n'),('1\n','1\n')])
add('4.5','Zal oʻrindiqlari','Ikki qatorda qatorlar r va ustunlar c (1..10) beriladi. Har qatorda oʻrindiqlarni i-j koʻrinishda, boʻshliq bilan ajratib chiqaring. Indekslar 1 dan boshlanadi.','r=int(input())\nc=int(input())\nfor i in range(1,r+1):\n for j in range(1,c+1):\n  print(str(i)+"-"+str(j),end=" " if j<c else "\\n")',[('2\n2\n','1-1 1-2\n2-1 2-2\n'),('1\n1\n','1-1\n')],2)
add('5.8','Yoʻlak zinapoyalari','n (0..20) pogʻona beriladi. Har safar 1 yoki 2 pogʻona chiqish mumkin. Turli chiqish usullari sonini chiqaring. n=0 uchun bitta boʻsh usul bor.','def ways(n):\n if n<2: return 1\n return ways(n-1)+ways(n-2)\nprint(ways(int(input())))',[('0\n','1\n'),('4\n','5\n'),('6\n','13\n')],2)
add('6.1','Savdo medianasi','Bitta qatorda toq miqdordagi butun savdo qiymatlari beriladi (1..99 ta, har biri 0..10000). Tartiblanganda oʻrtadagi qiymatni chiqaring.','a=sorted(map(int,input().split()))\nprint(a[len(a)//2])',[('9 1 5\n','5\n'),('7\n','7\n'),('2 2 8 1 5\n','2\n')],2)
add('6.2','Bekor qilingan buyurtma','Birinchi qatorda butun buyurtma IDlari (1..100 ta), ikkinchi qatorda bekor qilingan ID beriladi. Faqat birinchi uchrashuvni oʻchiring. Topilmasa roʻyxat oʻzgarmasin. Natijani boʻshliq bilan chiqaring.','a=list(map(int,input().split()))\nx=int(input())\nif x in a: a.remove(x)\nprint(*a)',[('1 2 2 3\n2\n','1 2 3\n'),('1 3\n2\n','1 3\n'),('7\n7\n','\n')])
add('6.3','Zaxirasi kam mahsulotlar','Birinchi qatorda zaxiralar (1..100 ta, 0..1000), ikkinchi qatorda minimal kerakli zaxira k (0..1000) beriladi. Har mahsulotni kamida k ga yetkazish uchun kerakli qoʻshimcha miqdorlarni chiqaring.','a=list(map(int,input().split()))\nk=int(input())\nprint(*[max(0,k-x) for x in a])',[('2 8 0\n5\n','3 0 5\n'),('5\n5\n','0\n'),('1 2\n0\n','0 0\n')])
add('6.4','Eng band zal','Birinchi qatorda r va c (1..20), keyingi r qatorda c ta 0/1: band oʻrindiqlar. Eng koʻp band oʻrindiqli birinchi qator raqamini chiqaring.','r,c=map(int,input().split())\na=[list(map(int,input().split())) for _ in range(r)]\nt=[sum(row) for row in a]\nprint(t.index(max(t))+1)',[('2 3\n1 0 1\n1 1 1\n','2\n'),('2 1\n0\n0\n','1\n')],2)
add('6.6','Ikki kurs oʻquvchilari','Ikki qatorda kurslarga yozilgan ismlar beriladi (kamida bittadan, probelsiz lotin ismlari). Ikkala kursda qatnashadigan noyob ismlar sonini chiqaring.','a=set(input().split())\nb=set(input().split())\nprint(len(a&b))',[('Ali Vali Ali\nVali Lola\n','1\n'),('Ali\nLola\n','0\n'),('Ali Vali\nVali Ali\n','2\n')])
add('6.6','Yangi mehmonlar','Kecha va bugun kelgan mehmonlar IDlari ikki qatorda beriladi. Bugun kelib, kecha kelmagan noyob IDlarni son boʻyicha oʻsish tartibida chiqaring.','a=set(map(int,input().split()))\nb=set(map(int,input().split()))\nprint(*sorted(b-a))',[('1 2\n2 5 3 5\n','3 5\n'),('1\n1\n','\n'),('9\n8 7\n','7 8\n')])
add('6.8','Ovozlar hisoboti','Bitta qatorda nomzod ismlari beriladi (1..100 ta). Eng koʻp ovoz olgan ismni chiqaring. Tenglikda lotin belgilarining leksikografik tartibida birinchi ism gʻolib.','votes={}\nfor s in input().split(): votes[s]=votes.get(s,0)+1\nprint(min(votes,key=lambda s:(-votes[s],s)))',[('Ali Vali Ali\n','Ali\n'),('Vali Ali\n','Ali\n'),('Lola\n','Lola\n')],2)
add('6.8','Birinchi noyob belgi','Bitta qatorda 1..100 ta kichik lotin harfi beriladi. Faqat bir marta uchragan birinchi belgini chiqaring. Bunday belgi boʻlmasa YOQ.','s=input()\nd={}\nfor c in s: d[c]=d.get(c,0)+1\nprint(next((c for c in s if d[c]==1),"YOQ"))',[('abac\n','b\n'),('aabb\n','YOQ\n'),('z\n','z\n')],2)
add('6.10','Qavsli ifoda','Faqat ( va ) belgilaridan iborat satr beriladi (0..100 belgi). Qavslar muvozanatli boʻlsa HA, aks holda YOQ.','s=input()\nstack=[]\nok=True\nfor c in s:\n if c=="(": stack.append(c)\n elif stack: stack.pop()\n else: ok=False; break\nprint("HA" if ok and not stack else "YOQ")',[('(())\n','HA\n'),(')(\n','YOQ\n'),('\n','HA\n')],2)
add('6.11','Navbatdagi mijoz','Birinchi qatorda n (1..100), keyingi n qatorda kel ISM yoki xizmat buyrugʻi beriladi. Har xizmat buyrugʻida navbatdagi ismni, navbat boʻsh boʻlsa BOSH chiqaring.','from collections import deque\nq=deque()\nfor _ in range(int(input())):\n cmd=input().split()\n if cmd[0]=="kel": q.append(cmd[1])\n else: print(q.popleft() if q else "BOSH")',[('4\nkel Ali\nkel Vali\nxizmat\nxizmat\n','Ali\nVali\n'),('1\nxizmat\n','BOSH\n')],2)
add('6.12','Narxlar va miqdorlar','Ikki qatorda teng uzunlikdagi narxlar va miqdorlar (1..100 ta, 0..10000) beriladi. Umumiy chek summasini chiqaring.','p=list(map(int,input().split()))\nq=list(map(int,input().split()))\nprint(sum(a*b for a,b in zip(p,q)))',[('10 20\n2 3\n','80\n'),('5\n0\n','0\n'),('0 2\n9 4\n','8\n')])
add('6.13','Yetkazish tartibi','n (1..100), keyingi n qatorda ism va masofa (0..1000) beriladi. Masofa boʻyicha oʻsish tartibida ismlarni chiqaring. Teng masofada dastlabki tartib saqlansin.','a=[]\nfor _ in range(int(input())):\n name,d=input().split();a.append((name,int(d)))\nprint(*[x[0] for x in sorted(a,key=lambda x:x[1])])',[('3\nAli 5\nVali 2\nLola 5\n','Vali Ali Lola\n'),('1\nAli 0\n','Ali\n')],2)
add('7.2','Xavfsiz son kiritish','Bitta qatorda matn beriladi. int() uni oʻgira olsa ikki baravarini, ValueError boʻlsa XATO chiqaring.','try: print(int(input())*2)\nexcept ValueError: print("XATO")',[('12\n','24\n'),('abc\n','XATO\n'),('-3\n','-6\n')])
add('7.3','Boʻlish xizmati','Ikki qatorda matn beriladi. Butun songa oʻgirish xatosi boʻlsa SON_XATO, maxraj nol boʻlsa NOL, aks holda boʻlinmani ikki kasr xonasi bilan chiqaring.','try:\n a=int(input()); b=int(input()); print(f"{a/b:.2f}")\nexcept ValueError: print("SON_XATO")\nexcept ZeroDivisionError: print("NOL")',[('5\n2\n','2.50\n'),('1\n0\n','NOL\n'),('x\n2\n','SON_XATO\n')],2)
add('10.6','JSON buyurtmasi','Bitta qatorda JSON obyekt: items roʻyxatida price va qty manfiy boʻlmagan butun sonlar. Jami summani chiqaring. Roʻyxat boʻsh boʻlishi mumkin.','import json\nd=json.loads(input())\nprint(sum(x["price"]*x["qty"] for x in d["items"]))',[('{"items":[{"price":5,"qty":3}]}\n','15\n'),('{"items":[]}\n','0\n'),('{"items":[{"price":2,"qty":3},{"price":9,"qty":0}]}\n','6\n')])
add('10.8','Muddat oxiri','Ikki qatorda YYYY-MM-DD sanasi va kunlar soni k (0..365) beriladi. k kundan keyingi sanani shu formatda chiqaring. Sanalar 2000..2090 yillarda.','from datetime import date,timedelta\nd=date.fromisoformat(input())\nk=int(input())\nprint(d+timedelta(days=k))',[('2024-02-28\n1\n','2024-02-29\n'),('2025-12-31\n1\n','2026-01-01\n'),('2026-01-01\n0\n','2026-01-01\n')])
add('10.14','Bir xil toʻplamlar','Ikki qatorda qalamlar a va daftarlar b (1..100000) beriladi. Har toʻplam tarkibi bir xil, hech narsa ortmaydi. Eng koʻp nechta toʻplam tuzish mumkin?','import math\na=int(input())\nb=int(input())\nprint(math.gcd(a,b))',[('12\n18\n','6\n'),('7\n5\n','1\n'),('8\n8\n','8\n')])
add('10.15','Pochta indeksini tekshirish','Bitta qatorda matn beriladi. U aynan 6 ta ASCII raqamdan iborat boʻlsa HA, aks holda YOQ.','import re\nprint("HA" if re.fullmatch(r"[0-9]{6}",input()) else "YOQ")',[('100000\n','HA\n'),('12345\n','YOQ\n'),('1234567\n','YOQ\n'),('١٢٣٤٥٦\n','YOQ\n')])
add('10.17','Pulni aniq yaxlitlash','Bitta qatorda manfiy boʻlmagan oʻnlik narx (0..1000000, nuqta bilan) beriladi. ROUND_HALF_UP bilan 2 kasr xonasiga yaxlitlab chiqaring.','from decimal import Decimal,ROUND_HALF_UP\nprint(Decimal(input()).quantize(Decimal("0.01"),rounding=ROUND_HALF_UP))',[('2.675\n','2.68\n'),('1\n','1.00\n'),('0.004\n','0.00\n')],2)
add('10.19','Xabar dayjesti','Bitta qatorda ASCII matn (0..100 belgi) beriladi. UTF-8 baytlarining SHA-256 dayjestini kichik harflarda chiqaring.','import hashlib\nprint(hashlib.sha256(input().encode()).hexdigest())',[('abc\n','ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad\n'),('\n','e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855\n')])
add('6.8','Ikki xarid bilan maqsad','Birinchi qatorda narxlar (2..100 ta musbat butun), ikkinchi qatorda maqsad summa beriladi. Turli indekslardagi ikkita narx yigʻindisi maqsadga teng boʻlsa HA, aks holda YOQ.','a=list(map(int,input().split()))\nt=int(input())\nseen=set()\nok=False\nfor x in a:\n if t-x in seen: ok=True;break\n seen.add(x)\nprint("HA" if ok else "YOQ")',[('2 7 11\n9\n','HA\n'),('3 5\n6\n','YOQ\n'),('3 3\n6\n','HA\n')],3)
add('6.1','Eng foydali ketma-ket davr','Bitta qatorda 1..100 ta kunlik foyda yoki zarar (-1000..1000) beriladi. Kamida bir kunlik uzluksiz davrning eng katta yigʻindisini chiqaring.','a=list(map(int,input().split()))\ncur=best=a[0]\nfor x in a[1:]:\n cur=max(x,cur+x);best=max(best,cur)\nprint(best)',[('-2 3 -1 4 -5\n','6\n'),('-5 -2 -8\n','-2\n'),('7\n','7\n')],3)

def main():
 assert len(TASKS)==50,len(TASKS)
 exercises=[]
 for i,t in enumerate(TASKS,1):
  for case in t['tests']:
   r=subprocess.run([sys.executable,'-I','-c',t['solution']],input=case['stdin'],text=True,capture_output=True,timeout=3)
   assert r.returncode==0 and r.stdout==case['expect'],(t['title'],r.stdout,case,r.stderr)
  exercises.append(dict(t,id=f"lab-v2-{i:03}",kind='prog',starter='# Kodingizni shu yerga yozing\n',hint=None,files=[]))
 from practical_progression import TASKS as progression
 for i,t in enumerate(progression,1):
  exercises.append(dict(t,id=f"lab-v3-{i:03}"))
 from practical_extra import TASKS as extra, QUIZZES
 for i,task in enumerate(extra,1):
  for case in task['tests']:
   # Fresh isolated interpreter for every test: no namespace/state leakage.
   expression = case['call']
   if 'raises' in case:
    check = f"\ntry:\n    {expression}\nexcept {case['raises']}:\n    print('EXPECTED_EXCEPTION')\nelse:\n    raise AssertionError('Exception required')\n"
    expected = 'EXPECTED_EXCEPTION\n'
   else:
    check = f"\nprint(repr({expression}))\n"
    expected = case['expect']+'\n'
   result=subprocess.run([sys.executable,'-I','-c',task['solution']+check],text=True,capture_output=True,timeout=3)
   assert result.returncode==0 and result.stdout==expected,(task['title'],case,result.stdout,result.stderr)
  exercises.append(dict(task,id=f"lab-v2-extra-{i:03}"))
 for i,quiz in enumerate(QUIZZES,1):
  assert len(set(quiz['options']))==len(quiz['options'])
  assert 0<=quiz['answer']<len(quiz['options'])
  exercises.append(dict(quiz,id=f"lab-v2-quiz-{i:03}"))
 from practice_30 import TASKS as topic_sets
 from practice_next import TASKS as next_sets
 from practice_matrix import TASKS as matrix_sets
 from practice_sets import TASKS as set_tasks
 from practice_dict import TASKS as dict_tasks
 from practice_groups import TASKS as group_tasks
 from practice_arrays import TASKS as array_tasks
 from practice_stack import TASKS as stack_tasks
 from practice_queue import TASKS as queue_tasks
 topic_sets = topic_sets + next_sets + matrix_sets + set_tasks + dict_tasks + group_tasks + array_tasks + stack_tasks + queue_tasks
 from batch_213 import TASKS as batch_tasks
 from batch_214 import TASKS as operator_tasks
 from batch_215 import load as load_new_workbooks
 from batch_216 import load as load_applied_workbooks
 topic_sets = topic_sets + batch_tasks + operator_tasks + load_new_workbooks() + load_applied_workbooks()
 from practice_exceptions import TASKS as exception_tasks
 from practice_files import TASKS as file_tasks
 from practice_oop import TASKS as oop_tasks
 from practice_database import TASKS as db_tasks
 from practice_simulation import TASKS as sim_tasks
 from practice_syntax import TASKS as syntax_tasks
 from practice_print import TASKS as print_tasks
 from practice_comments import TASKS as comment_tasks
 from practice_variables import TASKS as variable_tasks
 from practice_assignment import TASKS as assignment_tasks
 from practice_scope import TASKS as scope_tasks
 from practice_types import TASKS as type_tasks
 from practice_casting import TASKS as casting_tasks
 from practice_numbers import TASKS as number_tasks
 from practice_logic import TASKS as logic_tasks
 from practice_text_basics import TASKS as text_basics_tasks
 from practice_escape import TASKS as escape_tasks
 from practice_membership import TASKS as membership_tasks
 from practice_match import TASKS as match_tasks
 from practice_arguments import TASKS as argument_tasks
 from function_workbooks import load as load_function_workbooks
 from runtime_workbooks import load as load_runtime_workbooks
 from exception_workbooks import load as load_exception_workbooks
 from object_workbooks import load as load_object_workbooks
 topic_sets += exception_tasks + file_tasks + oop_tasks + db_tasks + sim_tasks + syntax_tasks + print_tasks + comment_tasks + variable_tasks + assignment_tasks + scope_tasks + type_tasks + casting_tasks + number_tasks + logic_tasks + text_basics_tasks + escape_tasks + membership_tasks + match_tasks + argument_tasks + load_function_workbooks() + load_runtime_workbooks() + load_exception_workbooks() + load_object_workbooks()
 from advanced_objects import load as load_advanced_objects
 topic_sets += load_advanced_objects()
 from model_modules import load as load_model_modules
 topic_sets += load_model_modules()
 from package_labs import load as load_package_labs
 topic_sets += load_package_labs()
 from standard_labs import load as load_standard_labs
 topic_sets += load_standard_labs()
 from utility_labs import load as load_utility_labs
 topic_sets += load_utility_labs()
 from packaging_labs import load as load_packaging_labs
 topic_sets += load_packaging_labs()
 from service_labs import load as load_service_labs
 topic_sets += load_service_labs()
 from document_labs import load as load_document_labs
 topic_sets += load_document_labs()
 from framework_labs import load as load_framework_labs
 topic_sets += load_framework_labs()
 from django_final import load as load_final_django
 topic_sets += load_final_django()
 exercises.extend(topic_sets)
 assert len({x['id'] for x in exercises})==len(exercises)
 assert len({x.get('title',x.get('q','')) for x in exercises if x['kind']!='quiz'})==len(TASKS)+len(extra)+len(progression)+len(topic_sets)
 out=ROOT/'src/data/practical.json';out.write_text(json.dumps(exercises,ensure_ascii=False,indent=2))
 print(f'{len(TASKS)+len(extra)+len(progression)+len(topic_sets)} coding tasks, {len(QUIZZES)} quizzes, {sum(len(t["tests"]) for t in TASKS+extra+progression+topic_sets)} reference cases PASS')
if __name__=='__main__':main()
