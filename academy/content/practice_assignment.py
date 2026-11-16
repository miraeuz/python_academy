"""2.5: unpacking, chained assignment and simultaneous state updates."""
from html import escape
TASKS=[]
def lab(title, goal, source, expected, words=False):
    samples=['Ali Gul Nur','Q01 B02 X03','A A B','Sharq Gʻarb Janub'] if words else ['8 3 2','0 0 0','12 4 3','7 1 5']
    read='input().split()' if words else 'map(int, input().split())'
    i=len(TASKS)+1
    TASKS.append(dict(id=f'practice30-2.5-m{i:02}',topic='2.5',kind='prog',collection='practice30',lv=1+(i-1)//10,title=title,
        prompt=escape('Bir qatorda boʻshliq bilan ajratilgan uchta '+('soʻz' if words else 'butun son')+' beriladi. '+goal),
        starter='# Qiymatlarni bir qatorda oʻqing.\n',solution=source.replace('READ',read).replace('~','\n')+'\n',
        files=[],hint=None,tests=[dict(stdin=s+'\n',expect=str(e)+'\n') for s,e in zip(samples,expected,strict=True)]))

lab('Davomatning birinchi ustuni','Ism, guruh va xona kodini mos nomlarga ajrating. Faqat ismni chiqaring.','ism,guruh,xona=READ~print(ism)',['Ali','Q01','A','Sharq'],True)
lab('Guruhni ajratib olish','Kurs, guruh va bino berilgan. Faqat oʻrtadagi guruh nomini chiqaring.','kurs,guruh,bino=READ~print(guruh)',['Gul','B02','A','Gʻarb'],True)
lab('Yoʻlning ikki cheti','Uch bekatdan birinchi va oxirgisini bitta qatorda chiqaring.','bosh,oraliq,oxir=READ~print(bosh,oxir)',['Ali Nur','Q01 X03','A B','Sharq Janub'],True)
lab('Podiumda joylashish','Bronza, kumush va oltin sohiblari berilgan. Oltindan boshlab har birini alohida satrda chiqaring.','bronza,kumush,oltin=READ~print(oltin,kumush,bronza,sep="\\n")',['Nur\nGul\nAli','X03\nB02\nQ01','B\nA\nA','Janub\nGʻarb\nSharq'],True)
lab('Vaqt uchligini oʻqish','Soat, daqiqa va soniyani ajrating. Boshlangʻich nollar qoʻshmasdan ikki nuqta bilan ulang.','h,m,s=READ~print(h,m,s,sep=":")',['8:3:2','0:0:0','12:4:3','7:1:5'])
lab('Bir xil boshlangʻich limit','Birinchi son umumiy limit, qolganlari kelgusi buyurtmalar. Uch kassaga zanjirli tayinlash bilan bir xil limit bering va uchalasini chiqaring.','limit,b,c=READ~chap=orta=ong=limit~print(chap,orta,ong)',['8 8 8','0 0 0','12 12 12','7 7 7'])
lab('Ikki tarozi farqi','Brutto, tara va quti raqami berilgan. Quti raqami va sof massani bitta qatorda chiqaring.','brutto,tara,kod=READ~print(kod,brutto-tara)',['2 5','0 0','3 8','5 6'])
lab('Chipta nusxalari','Chipta kodi va ikki xizmat belgisi berilgan. Bitta tayinlash bilan kodni ikki nusxaga yozing. Nusxalarni / bilan ajrating.','kod,a,b=READ~asl=nusxa=kod~print(asl,nusxa,sep="/")',['Ali/Ali','Q01/Q01','A/A','Sharq/Sharq'],True)
lab('Koordinata oʻqlari','x,y,z berilgan. x va y ni bitta tayinlash bilan almashtiring. Natijani x y z tartibida chiqaring.','x,y,z=READ~x,y=y,x~print(x,y,z)',['3 8 2','0 0 0','4 12 3','1 7 5'])
lab('Ikki javondagi jami','Uchta javondagi kitoblar soni berilgan. Birinchi ikki javon yigʻindisi va uchinchining sonini chiqaring.','a,b,c=READ~print(a+b,c)',['11 2','0 0','16 3','8 5'])
lab('Rollarning chap aylanishi','Uch oʻquvchi chapga bir oʻrin siljisin. Bir vaqtda tayinlab yangi tartibni yozing.','a,b,c=READ~a,b,c=b,c,a~print(a,b,c)',['Gul Nur Ali','B02 X03 Q01','A B A','Gʻarb Janub Sharq'],True)
lab('Aylanma yetkazish manzili','Uch punktning oxirgisi birinchiga, birinchisi ikkinchiga, ikkinchisi oxirgiga oʻtsin. Yangi tartibni chiqaring.','a,b,c=READ~a,b,c=c,a,b~print(a,b,c)',['Nur Ali Gul','X03 Q01 B02','B A A','Janub Sharq Gʻarb'],True)
lab('Ikki datchik siljishi','a,b va tuzatish k berilgan. Bir vaqtda birinchi oʻlchovga k qoʻshing va ikkinchisidan k ayiring. Yangi oʻlchovlarni chiqaring.','a,b,k=READ~a,b=a+k,b-k~print(a,b)',['10 1','0 0','15 1','12 -4'])
lab('Qoʻshni bekat masofalari','Yoʻl ustidagi uch koordinata a,b,c. Bir qatorda b−a va c−b ishorali siljishlarini hisoblab chiqaring.','a,b,c=READ~bir,ikki=b-a,c-b~print(bir,ikki)',['-5 -1','0 0','-8 -1','-6 4'])
lab('Tarifning ikkita nusxasi','Asosiy tarif, birinchi ustama va ikkinchi ustama berilgan. Ikki tarifni asosiy qiymatdan boshlang va har biriga oʻz ustamasini qoʻshing.','asos,u,v=READ~a=b=asos~a,b=a+u,b+v~print(a,b)',['11 10','0 0','16 15','8 12'])
lab('Eski belgi bilan qayta yorliqlash','a,b,c kodlar berilgan. Bir vaqtda a qiymatini b ga, b qiymatini ham eski b ga, c qiymatini eski a ga tenglang. Yangi uchlikni yozing.','a,b,c=READ~a,b,c=b,b,a~print(a,b,c)',['Gul Gul Ali','B02 B02 Q01','A A A','Gʻarb Gʻarb Sharq'],True)
lab('Kassa farqi va yigʻindisi','Ikki kassa a,b va zaxira c berilgan. Kassalarni bir vaqtda eski a+b va a−b bilan almashtiring. Zaxirani oxirida yozing.','a,b,c=READ~a,b=a+b,a-b~print(a,b,c)',['11 5 2','0 0 0','16 8 3','8 6 5'])
lab('Toʻplam va ortiqcha dona','Qutilar soni, har qutidagi dona va alohida dona berilgan. Qutilardagi dona va barcha donalar sonini bir qatorda yozing.','q,n,z=READ~quti,jami=q*n,q*n+z~print(quti,jami)',['24 26','0 0','48 51','7 12'])
lab('Qabul oynasi siljishi','Eski ikki xabar va yangi xabar beriladi. Oynada oxirgi ikki xabar qolsin. Oynadan chiqqan xabarni alohida satrda, soʻng qolgan ikkitasini bitta qatorda yozing.','a,b,yangi=READ~chiqdi,a,b=a,b,yangi~print(chiqdi)~print(a,b)',['Ali\nGul Nur','Q01\nB02 X03','A\nA B','Sharq\nGʻarb Janub'],True)
lab('Qoldiq va harakat','Ertalabki qoldiq, kirim, chiqim berilgan. Sof oʻzgarish va yakuniy qoldiqni bir vaqtda tayinlang, shu tartibda chiqaring.','q,k,ch=READ~farq,oxir=k-ch,q+k-ch~print(farq,oxir)',['1 9','0 0','1 13','-4 3'])
lab('Har biriga boshqalarning jami','a,b,c guruhlar oʻz koʻrsatkichlari oʻrniga qolgan ikkita guruhning eski koʻrsatkichlari yigʻindisini oladi. Yangi uchlikni chiqaring.','a,b,c=READ~a,b,c=b+c,a+c,a+b~print(a,b,c)',['5 10 11','0 0 0','7 15 16','6 12 8'])
lab('Ikki davrli oʻsish','a,b boshlangʻich qiymatlar, k doimiy qoʻshimcha. Har davrda yangi juftlik (eski b, eski a+eski b+k). Ikki davrdan keyingi juftlikni chiqaring.','a,b,k=READ~a,b=b,a+b+k~a,b=b,a+b+k~print(a,b)',['13 18','0 0','19 26','13 19'])
lab('Kassalar solishtiruv varagʻi','Kassalar a,b va oʻtkazma k. Avval eski juftlikni saqlang. Birinchidan ikkinchiga k oʻtkazing. Birinchi satr eski, ikkinchisi yangi qoldiqlar.','a,b,k=READ~old_a,old_b=a,b~a,b=a-k,b+k~print(old_a,old_b)~print(a,b)',['8 3\n6 5','0 0\n0 0','12 4\n9 7','7 1\n2 6'])
lab('Uch bosqichli oʻlchov jurnali','Dastlabki qiymat va ikki ishorali oʻzgarish berilgan. Boshlangʻich, birinchi yangilanishdan keyingi va ikkinchidan keyingi qiymatni bir qatorda chiqaring.','a,b,c=READ~old,orta,oxir=a,a+b,a+b+c~print(old,orta,oxir)',['8 11 13','0 0 0','12 16 19','7 8 13'])
lab('Ikki burilishli robot','x,y koordinatalar va qadam k. Avval robotni (y,−x) nuqtasiga burang. Keyin x ga k qoʻshib y dan k ayiring. Oxirgi koordinatani yozing.','x,y,k=READ~x,y=y,-x~x,y=x+k,y-k~print(x,y)',['5 -10','0 0','7 -15','6 -12'])
lab('Arxivning oldingi ikki nashri','Uch nom eski, kecha va bugun tartibida berilgan. Avval bugungi nomni, keyin ikki eski nomni yangidan eskiga qarab bitta satrda yozing. Ikki qator hosil boʻlsin.','eski,kecha,bugun=READ~joriy,oldingi,birinchi=bugun,kecha,eski~print(joriy)~print(oldingi,birinchi)',['Nur\nGul Ali','X03\nB02 Q01','B\nA A','Janub\nGʻarb Sharq'],True)
lab('Omborlar orasidagi ikki reys','a,b omborlardan avval a dan b ga k dona, keyin b dan a ga 1 dona qaytariladi. k=0 boʻlsa ham ikkinchi reys 1 dona hisoblanadi. Hisobdagi manfiy qiymatga ruxsat bor. Ikkala reysdan keyingi qoldiqlarni alohida satrlarda yozing.','a,b,k=READ~a,b=a-k,b+k~print(a,b)~a,b=a+1,b-1~print(a,b)',['6 5\n7 4','0 0\n1 -1','9 7\n10 6','2 6\n3 5'])
lab('Uchta mustaqil ogʻish','Uchta oʻlchov a,b,c berilgan. Har biridan keyingi oʻlchovni ayiring, oxirgidan birinchini ayiring. Bir vaqtda yangilab natijani chiqaring.','a,b,c=READ~a,b,c=a-b,b-c,c-a~print(a,b,c)',['5 1 -6','0 0 0','8 1 -9','6 -4 -2'])
lab('Kvitansiya qayta hisoblandi','Dona, eski narx va yangi narx berilgan. Ikki umumiy summani birga hisoblang. Birinchi satrda eski va yangi summa, ikkinchisida yangidan eskini ayirgandagi farq chiqsin.','n,a,b=READ~old,new=n*a,n*b~print(old,new)~print(new-old)',['24 16\n-8','0 0\n0','48 36\n-12','7 35\n28'])
lab('Smena natijasini tiklash','a,b,c smena koʻrsatkichlarining nusxasini saqlang. Yangilangan qiymatlar mos ravishda a+b, b+c, c+a boʻlsin. Avval yangi uchlikni, soʻng nusxadan tiklangan asl uchlikni yozing.','a,b,c=READ~x,y,z=a,b,c~a,b,c=a+b,b+c,c+a~print(a,b,c)~a,b,c=x,y,z~print(a,b,c)',['11 5 10\n8 3 2','0 0 0\n0 0 0','16 7 15\n12 4 3','8 6 12\n7 1 5'])
