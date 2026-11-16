"""Deterministic simulations. The four grading traces are fixed independently of solutions."""
from html import escape
from textwrap import indent

TASKS = []
# Each experiment starts a fresh Random(seed) and draws n six-sided dice.
CASES = [(7,0),(2,1),(8,5),(19,12)]
def exercise(title,prompt,body,answers):
    i=len(TASKS)+1
    signature='def yechim(seed, n):'
    setup='from random import Random\nrng = Random(seed)\na = [rng.randint(1, 6) for _ in range(n)]\n'
    TASKS.append(dict(id=f'practice30-14.13-j{i:02}',topic='14.13',kind='func',name='yechim',
        lv=1+(i-1)//10,collection='practice30',title=title,
        prompt=escape('Random(seed) generatorini yarating. randint(1, 6) orqali ketma-ket n ta natija oling. '+prompt),
        starter=signature+'\n    pass\n',solution=signature+'\n'+indent(setup+body.replace('~','\n'),'    '),
        files=[],hint=None,tests=[dict(call=f'yechim({s}, {n})',expect=repr(v)) for (s,n),v in zip(CASES,answers,strict=True)]))

exercise('Kubik bayonnomasi','Natijalarni tushgan tartibda roʻyxat qilib qaytaring.','return a',[[],[1],[2,3,4,2,2],[6,1,5,1,5,2,4,3,5,3,5,2]])
exercise('Oʻyin ochkolari','Har tashlash yuzidagi qiymatcha ochko beradi. Jami ochkoni hisoblang.','return sum(a)',[0,1,13,42])
exercise('Olti tushishlari','Olti ochkolik tashlashlar sonini bering.','return a.count(6)',[0,0,0,1])
exercise('Tanga oʻrniga kubik','Juft natija gerb, toq natija raqam. [gerb soni, raqam soni] qaytaring.','juft=sum(x%2==0 for x in a)~return [juft,len(a)-juft]',[[0,0],[0,1],[4,1],[4,8]])
exercise('Eng baland sakrash','Eng katta natijani qaytaring. Tashlashsiz tajribada None.','return max(a,default=None)',[None,1,4,6])
exercise('Qizil chiroq signali','1 yoki 2 qizil chiroqni bildiradi. Birinchi qizil tashlashning 1 asosli raqamini qaytaring. Hech qachon yonmasa 0.','return next((i for i,x in enumerate(a,1) if x<=2),0)',[0,1,1,2])
exercise('Ruletkadagi ranglar','1–2 uchun Q, 3–4 uchun Y, 5–6 uchun K yozib, natijani bitta satrda qaytaring.',"return ''.join('QYK'[(x-1)//2] for x in a)",['','Q','QYYQQ','KQKQKQYYKYKQ'])
exercise('Tajriba koʻlami','Tajriba davomida necha turli yuz tushganini toping.','return len(set(a))',[0,1,3,6])
exercise('Kafolatli mukofot','Har tashlash uchun kamida 3 ochko beriladi. Yuz kattaroq boʻlsa yuz qiymati beriladi. Jami mukofotni toping.','return sum(max(3,x) for x in a)',[0,3,16,48])
exercise('Kuzatuv chegaralari','Eng kichik va eng katta natija orasidagi farqni toping. Tajriba boʻsh boʻlsa 0.','return max(a)-min(a) if a else 0',[0,0,2,5])
exercise('Yuzlar gistogrammasi','1 dan 6 gacha har yuz necha marta tushganini shu tartibdagi roʻyxatda bering.','return [a.count(i) for i in range(1,7)]',[[0]*6,[1,0,0,0,0,0],[0,3,1,1,0,0],[2,2,2,1,4,1]])
exercise('Tekis yoʻldagi sayr','Boshlanish nuqtasi 0. Juft natijada +1, toqda −1 qadam yuring. Har qadamdan keyingi joylarni qaytaring.','p=0~out=[]~for x in a:~    p+=1 if x%2==0 else -1~    out.append(p)~return out',[[],[-1],[1,0,1,2,3],[1,0,-1,-2,-3,-2,-1,-2,-3,-4,-5,-4]])
exercise('Ikki kubikli partiyalar','Natijalarni ketma-ket juftlang. Har toʻliq juftlik yigʻindisini qaytaring. Oxirgi yolgʻiz tashlash olinmaydi.','return [x+y for x,y in zip(a[::2],a[1::2])]',[[],[],[5,6],[7,6,7,7,8,7]])
exercise('Kubik tajribasi — Birinchi takror vaqti','Avval tushgan yuz ilk bor yana tushgan tashlash raqamini bering. Raqamlar 1 dan boshlanadi. Takror boʻlmasa 0.','seen=set()~for i,x in enumerate(a,1):~    if x in seen: return i~    seen.add(x)~return 0',[0,0,4,4])
exercise('Bonus turiga kirish','Yigʻindi ilk bor 10 ga yetgan yoki undan oshgan tashlash raqamini bering. Yetmasa None.','s=0~for i,x in enumerate(a,1):~    s+=x~    if s>=10: return i~return None',[None,None,4,3])
exercise('Gʻolib yuz','Eng koʻp tushgan yuzni toping. Tenglikda kichik yuzni tanlang. Boʻsh tajribada None.','return min(set(a),key=lambda x:(-a.count(x),x),default=None)',[None,1,2,5])
exercise('Nisbiy chastota foizi','Natija kamida 4 chiqishining tajribaviy foizini pastga yaxlitlab bering. Tajriba boʻsh boʻlsa 0.','return 100*sum(x>=4 for x in a)//len(a) if a else 0',[0,0,20,50])
exercise('Keskin almashishlar','Qoʻshni tashlashlar farqi moduli kamida 3 boʻlgan almashishlarni sanang.','return sum(abs(x-y)>=3 for x,y in zip(a,a[1:]))',[0,0,0,6])
exercise('Sovrinli juftlik','Tashlashlarni ustma-ust tushmaydigan juftlarga boʻling. Birinchi yutugʻi ikkinchisidan katta boʻlgan juftliklar sonini qaytaring.','return sum(x>y for x,y in zip(a[::2],a[1::2]))',[0,0,1,6])
exercise('Rekordlar kundaligi','Barcha oldingi natijalardan qatʼiy katta natijalarni tartibda qaytaring. Birinchi natija ham rekord.','out=[]~for x in a:~    if not out or x>out[-1]: out.append(x)~return out',[[],[1],[2,3,4],[6]])
exercise('Bekatdagi bir kassir','Har daqiqada x kishi keladi. Keyin kassir koʻpi bilan 3 kishiga xizmat qiladi. Navbat boshida boʻsh. [oxirgi navbat, xizmatdan keyingi maksimal navbat] ni qaytaring.','q=peak=0~for x in a:~    q=max(0,q+x-3)~    peak=max(peak,q)~return [q,peak]',[[0,0],[0,0],[0,1],[6,7]])
exercise('Tangalar qutisi','Qutida dastlab 5 tanga. Har turda 2 tanga toʻlab x tanga oling. Toʻlay olmasangiz oʻyinni tugating. [oʻynalgan turlar, qoldiq] qaytaring.','pul=5~tur=0~for x in a:~    if pul<2: break~    pul+=x-2~    tur+=1~return [tur,pul]',[[0,5],[1,4],[5,8],[12,23]])
exercise('Ombor navbatchiligi','Boshlangʻich zaxira 5. Har kuni x dona soʻraladi. Boricha soting, yetishmagan donalarni hisoblang. Savdodan keyin qoldiq 2 dan past boʻlsa 5 dona keltiring. [yakuniy zaxira, yetishmagan dona] qaytaring.','z=5~kam=0~for x in a:~    kam+=max(0,x-z)~    z=max(0,z-x)~    if z<2: z+=5~return [z,kam]',[[5,0],[4,0],[2,0],[3,10]])
exercise('Yurish chegaradan chiqdimi','Noldan boshlang. Juft tushsa +1, toq tushsa −1 yuring. Ilk bor +2 yoki −2 ga yetganda toʻxtang. [bajarilgan qadam, oxirgi joy] qaytaring.','p=k=0~for x in a:~    k+=1~    p+=1 if x%2==0 else -1~    if abs(p)==2: break~return [k,p]',[[0,0],[1,-1],[4,2],[4,-2]])
exercise('Uch ketma-ket gʻalaba','4, 5 yoki 6 gʻalaba hisoblanadi. Ketma-ket uchinchi gʻalaba ilk bor qaysi tashlashda keladi? Kelmasa eng uzun gʻalaba seriyasining manfiy uzunligini bering (seriyasiz 0).','run=best=0~for i,x in enumerate(a,1):~    run=run+1 if x>=4 else 0~    best=max(best,run)~    if run==3: return i~return -best',[0,0,-1,-1])
exercise('Kubiklar bilan Monte-Karlo','Natijalarni ketma-ket (x,y) juftlarga ajrating. [ikkala kubik teng chiqqan juftlar soni, toʻliq juftlar soni] qaytaring. Bu nisbat teng tushish ehtimolini baholaydi.','pairs=list(zip(a[::2],a[1::2]))~return [sum(x==y for x,y in pairs),len(pairs)]',[[0,0],[0,0],[0,2],[0,6]])
exercise('Albom qachon toʻladi','Har yuz bitta stiker turi. Oltita tur ham yigʻilgan birinchi tashlash raqamini qaytaring. Albom toʻlmasa yetishmagan yuzlar roʻyxatini oʻsish tartibida bering.','seen=set()~for i,x in enumerate(a,1):~    seen.add(x)~    if len(seen)==6: return i~return sorted(set(range(1,7))-seen)',[[1,2,3,4,5,6],[2,3,4,5,6],[1,5,6],8])
exercise('Poygada navbatma-navbat','Ikki oʻyinchi A dan boshlab navbat bilan x ochko oladi. Ilk bor 10 ochkoga yetgan oʻyinchi nomi va tashlash raqamini bering. Gʻolib chiqmasa ["-",0].',"""scores=[0,0]~for i,x in enumerate(a):~    player=i%2~    scores[player]+=x~    if scores[player]>=10: return ['AB'[player],i+1]~return ['-',0]""",[['-',0],['-',0],['-',0],['A',3]])
exercise('Chegarali lift yurishi','Lift 0-qavatdan boshlaydi. 1–3 tushsa bir qavat pastga, 4–6 tushsa yuqoriga yuradi. 0 dan pastga yoki 3 dan yuqoriga soʻrovda joyida qoladi. [oxirgi qavat, bajarilmagan soʻrovlar] qaytaring.','q=bad=0~for x in a:~    dest=q+(1 if x>=4 else -1)~    if 0<=dest<=3: q=dest~    else: bad+=1~return [q,bad]',[[0,0],[0,1],[0,3],[0,0]])
exercise('Ikki ishchi yuklamasi','Har buyurtma x daqiqa ish talab qiladi. Uni umumiy yuklamasi kichik ishchiga bering. Tenglikda birinchi ishchi oladi. Oxirida [birinchi yuklama, ikkinchi yuklama] qaytaring.','v=[0,0]~for x in a:~    worker=0 if v[0]<=v[1] else 1~    v[worker]+=x~return v',[[0,0],[1,0],[6,7],[20,22]])

# Explicit outcome paths complement the four common, reproducible traces.
def extra(number, seed, n, expected):
    TASKS[number-1]['tests'].append(dict(call=f'yechim({seed}, {n})',expect=repr(expected)))

extra(25,0,7,7)       # 4,4,1,3,5,4,4
extra(26,0,2,[1,1])   # 4,4
extra(28,0,6,['A',5])
