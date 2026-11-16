"""2.6: complete a function; the supplied caller prints results and module state."""
from html import escape
from textwrap import indent

TASKS=[]
def lab(title, fields, signature, body, caller, goal, outputs, words=False):
    values=['Ali Gul','A B','01 02','X X'] if words else ['8 3','0 0','12 4','7 1']
    reader=fields+' = '+('input().split()' if words else 'map(int, input().split())')+'\n\n'
    head=reader+'def '+signature+':\n'
    tail='\n\n'+caller.replace('~','\n')+'\n'
    i=len(TASKS)+1
    TASKS.append(dict(id=f'practice30-2.6-g{i:02}',topic='2.6',kind='prog',collection='practice30',
        title=title,lv=1+(i-1)//10,prompt=escape('Bir qatorda '+fields+' beriladi. '+goal+' Berilgan chaqiruv kodini saqlab, funksiya tanasini toʻldiring.'),
        starter=head+'    pass'+tail,solution=head+indent(body.replace('~','\n'),'    ')+tail,
        tests=[dict(stdin=v+'\n',expect=str(e)+'\n') for v,e in zip(values,outputs,strict=True)],hint=None,files=[]))

lab('Ekrandagi global nom','ism, guruh','kor()','return ism','print(kor())','kor() global ismni qaytarsin.',['Ali','A','01','X'],True)
lab('Guruhni funksiya ichidan oʻqish','ism, guruh','yorliq()','return guruh','print(ism, yorliq())','yorliq() global guruhni oʻqisin. Chaqiruvchi ism va guruhni chiqaradi.',['Ali Gul','A B','01 02','X X'],True)
lab('Oʻzgarmaydigan chipta narxi','narx, dona','summa()','return narx*dona','print(summa(), narx)','Global narx va dona asosida summani qaytaring. Narx saqlansin.',['24 8','0 0','48 12','7 7'])
lab('Hisoblagichga bitta bosish','hisob, qadam','bos()','global hisob~hisob += 1','bos()~print(hisob, qadam)','bos() global hisobni birga oshirsin. qadam oʻzgarmasin.',['9 3','1 0','13 4','8 1'])
lab('Mahalliy xona belgisi','xona, vaqtincha','sinov()','xona = vaqtincha~return xona','print(sinov(), xona)','Funksiyada xona nomli lokal qiymat vaqtincha ga teng boʻlsin. Global xona saqlansin.',['Gul Ali','B A','02 01','X X'],True)
lab('Yangi smena tayinlash','smena, yangi','almashtir()','global smena~smena = yangi','almashtir()~print(smena)','Global smena nomini yangi bilan almashtiring.',['Gul','B','02','X'],True)
lab('Qoldiq haqida taxmin','qoldiq, talab','taxmin()','return qoldiq-talab','print(taxmin(), qoldiq)','Ayirmani qaytaring, global ombor qoldigʻini saqlang.',['5 8','0 0','8 12','6 7'])
lab('Bir martalik ustama','ball, bonus','qosh()','global ball~ball += bonus','qosh()~print(ball)','Bonusni global ballga qoʻshing. Bonus qiymati oʻzgarmasin.',[11,0,16,8])
lab('Parametrning oʻz doirasi','kod, boshqa','nusxa(kod)','return kod','print(nusxa(boshqa), kod)','Parametr va global oʻzgaruvchi bir xil nomli. Funksiya unga uzatilgan qiymatni qaytarsin.',['Gul Ali','B A','02 01','X X'],True)
lab('Natijani lokal nomda saqlash','uzunlik, eni','yuza()','natija = uzunlik*eni~return natija','print(yuza(), uzunlik, eni)','Lokal natija orqali yuzani qaytaring. Oʻlchamlar saqlansin.',['24 8 3','0 0 0','48 12 4','7 7 1'])
lab('Ikki kunlik kirim','ombor, kunlik','kirim()','global ombor~ombor += kunlik','kirim()~print(ombor)~kirim()~print(ombor)','Har chaqiruvda kunlik kirimni global omborga qoʻshing.',['11\n14','0\n0','16\n20','8\n9'])
lab('Tarifni almashtirib eskisini olish','tarif, yangi','yangila()','global tarif~old = tarif~tarif = yangi~return old','print(yangila(), tarif)','Global tarifni yangilang. Almashtirishdan oldingi tarif qaytsin.',['8 3','0 0','12 4','7 1'])
lab('Sinov chegirmasi','narx, chegirma','hisobla(narx)','narx -= chegirma~return narx','print(hisobla(narx), hisobla(narx), narx)','Parametrdan global chegirmani ayiring. Takroriy hisobda asl narx saqlansin.',['5 5 8','0 0 0','8 8 12','6 6 7'])
lab('Qoldiqni nolga tushirish','qoldiq, yangi','yop()','global qoldiq~old=qoldiq~qoldiq=0~return old','print(yop(), qoldiq)~qoldiq=yangi~print(yop(), qoldiq)','Hisobni yopishda eski qoldiqni qaytaring va global qoldiqni nol qiling.',['8 0\n3 0','0 0\n0 0','12 0\n4 0','7 0\n1 0'])
lab('Qadam parametrga bogʻliq','raqam, qadam','siljit(n)','global raqam~raqam += n','siljit(qadam)~siljit(1)~print(raqam)','Har chaqiruvda berilgan n global raqamga qoʻshilsin.',[12,1,17,9])
lab('Bir xil nomli ikki hisob','hisob, namuna','ikkila(hisob)','return hisob*2','print(ikkila(namuna), ikkila(hisob), hisob)','Parametrni ikki baravar qilib qaytaring. Global hisob oʻzgarmasin.',['6 16 8','0 0 0','8 24 12','2 14 7'])
lab('Qabul qilingan yangi narx','narx, taklif','belgila(n)','global narx~narx=n','belgila(taklif)~print(narx)~belgila(narx+1)~print(narx)','Har safar global narxni parametr qiymatiga tenglang.',['3\n4','0\n1','4\n5','1\n2'])
lab('Zaldagi oʻrinlarni band qilish','joy, talab','band(n)','global joy~joy -= n~return joy','print(band(talab), band(0), joy)','Joy yetarli. Har safar n joyni band qilib yangi qoldiqni qaytaring.',['5 5 5','0 0 0','8 8 8','6 6 6'])
lab('Doim joriy sarlavha','nom, yangi','oqi()','return nom','print(oqi())~nom=yangi~print(oqi())','Har chaqiruvda ayni paytdagi global nomni qaytaring.',['Ali\nGul','A\nB','01\n02','X\nX'],True)
lab('Faqat bitta maydon global','asos, ustama','hisobla(ustama)','global asos~ustama += 1~asos += ustama','hisobla(ustama)~print(asos, ustama)','Lokal ustamani birga oshirib global asosga qoʻshing. Tashqi ustama saqlansin.',['12 3','1 0','17 4','9 1'])
lab('Ikki kassa oʻrtasida oʻtkazma','chap, ong','otkaz(n)','global chap, ong~chap -= n~ong += n','otkaz(ong)~print(chap, ong)','Chaqiruvda oʻng kassaning eski qoldigʻicha mablagʻ chapdan oʻngga oʻtkazilsin. Ikkala global qoldiqni yangilang.',['5 6','0 0','8 8','6 2'])
lab('Xronometrni qayta ishga tushirish','vaqt, qadam','yur(n)','global vaqt~old=vaqt~vaqt += n~return old','print(yur(qadam), yur(qadam), vaqt)','Har yurishda vaqtni n ga oshiring, ammo yurish boshlanishidagi vaqtni qaytaring.',['8 11 14','0 0 0','12 16 20','7 8 9'])
lab('Holatlar oʻrnini almashtirish','joriy, zaxira','qaytar()','global joriy, zaxira~joriy,zaxira=zaxira,joriy','qaytar()~print(joriy, zaxira)~qaytar()~print(joriy, zaxira)','Global joriy va zaxira joy almashsin. Ikki chaqiruv eski tartibni tiklaydi.',['Gul Ali\nAli Gul','B A\nA B','02 01\n01 02','X X\nX X'],True)
lab('Chegirma qoʻllashni bekor qilish','narx, chegirma','ozgartir(delta)','global narx~narx += delta~return narx','print(ozgartir(-chegirma), ozgartir(chegirma), narx)','Global narxni ishorali delta ga yangilab qaytaring. Ikkinchi chaqiruv birinchi oʻzgarishni bekor qiladi.',['5 8 8','0 0 0','8 12 12','6 7 7'])
lab('Navbatdagi ikkita chipta','raqam, qadam','chipta()','global raqam~old=raqam~raqam += qadam~return old','a=chipta()~b=chipta()~print(a,b,raqam)','Joriy chipta raqamini bering, soʻng global raqamni belgilangan qadamga oshiring.',['8 11 14','0 0 0','12 16 20','7 8 9'])
lab('Uzatmada manbani boʻshatish','manba, qabul','boshat()','global manba, qabul~qabul += manba~manba=0','boshat()~boshat()~print(manba,qabul)','Manbadagi hamma donani qabulga oʻtkazing. Ikkinchi chaqiruvda qayta sanalmasin.',['0 11','0 0','0 16','0 8'])
lab('Ikki hisobning ogʻishi','chap, ong','qiyos()','global chap, ong~chap,ong=chap+ong,chap-ong','qiyos()~print(chap,ong)~qiyos()~print(chap,ong)','Har chaqiruvda eski summa global chapga, eski ayirma global oʻngga yozilsin.',['11 5\n16 6','0 0\n0 0','16 8\n24 8','8 6\n14 2'])
lab('Oldingi koʻrsatkichni eslash','joriy, oldingi','olch(n)','global joriy, oldingi~oldingi,joriy=joriy,n~return joriy-oldingi','print(olch(oldingi), oldingi, joriy)~print(olch(joriy+1), oldingi, joriy)','Avvalgi joriy qiymat oldingi ga oʻtsin. n yangi joriy qiymat boʻlsin. Oʻzgarish miqdorini qaytaring.',['-5 8 3\n1 3 4','0 0 0\n1 0 1','-8 12 4\n1 4 5','-6 7 1\n1 1 2'])
lab('Smena ichidagi vaqtinchalik tarif','tarif, yangi','sinov(tarif)','return tarif*2','print(sinov(yangi),tarif)~tarif=yangi~print(sinov(tarif),tarif)','Lokal tarif boʻyicha ikki birlik narxini qaytaring. Global tarifni faqat tashqi dastur yangilaydi.',['6 8\n6 3','0 0\n0 0','8 12\n8 4','2 7\n2 1'])
lab('Ombor yozuvini qayta tiklash','qoldiq, zaxira','saqla_va_yoz(n)','global qoldiq, zaxira~zaxira,qoldiq=qoldiq,n','saqla_va_yoz(qoldiq+zaxira)~print(qoldiq,zaxira)~saqla_va_yoz(zaxira)~print(qoldiq,zaxira)','Har safar eski qoldiqni global zaxiraga saqlab, n ni global qoldiqqa yozing. Ikkinchi chaqiruvda saqlangan qiymat tiklanadi.',['11 8\n8 11','0 0\n0 0','16 12\n12 16','8 7\n7 8'])
