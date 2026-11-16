"""2.9: integer exactness, real-valued measurements and complex coordinates."""
from html import escape
TASKS = []
def lab(title, args, goal, expr, cases):
    number = len(TASKS)+1
    sig = f'def yechim({args}):'
    tests = [dict(call='yechim('+', '.join(map(repr,v))+')', expect=repr(y)) for v,y in cases]
    tests.append(dict(call='type('+tests[-1]['call']+').__name__',expect=repr(type(cases[-1][1]).__name__)))
    TASKS.append(dict(id=f'practice30-2.9-n{number:02}',topic='2.9',kind='func',name='yechim',
        collection='practice30',lv=1+(number-1)//10,title=title,prompt=escape(goal)+' <code>'+escape(sig[4:-1])+'</code>.',
        starter=sig+'\n    pass\n',solution=('import math\n\n' if 'math.' in expr else '')+sig+'\n    return '+expr+'\n',tests=tests,hint=None,files=[]))

lab('Arxivdagi keyingi yozuv','n','Butun identifikatordan keyingi raqamni int shaklida qaytaring. Juda katta qiymatda ham aniqlik saqlansin.','n+1',[((0,),1),((9,),10),((2**53,),9007199254740993),((10**24,),10**24+1)])
lab('Katakli maydon yuzasi','n','Tomoni n katak boʻlgan kvadratdagi kataklar sonini butun qiymatda toping.','n*n',[((0,),0),((3,),9),((11,),121),((100000001,),10000000200000001)])
lab('Sovuqning nolga masofasi','t','Haroratning noldan masofasini qaytaring. Kirish float.','abs(t)',[((-2.5,),2.5),((0.0,),0.0),((7.25,),7.25),((-0.125,),0.125)])
lab('Bir idishdagi ulush','litr, son','Jami litrni musbat son ta idishga teng taqsimlang. Bir idishdagi miqdor float boʻlsin.','litr/son',[((5,2),2.5),((6,3),2.0),((0,4),0.0),((1,8),0.125)])
lab('Toʻliq tokchalar','kitob, sigim','Kitoblar soni manfiy emas, sigʻim musbat. Toʻliq toʻladigan tokchalar sonini int qilib qaytaring.','kitob//sigim',[((19,6),3),((3,5),0),((12,4),3),((0,1),0)])
lab('Qutiga sigʻmagan dona','dona, sigim','Musbat sigʻimli qutilarni toʻldirgach, toʻliq qutiga yetmagan donalar sonini bering.','dona%sigim',[((17,5),2),((12,3),0),((2,7),2),((0,9),0)])
lab('Hisob raqamining oxiri','n','Butun n ning ishorasini hisobga olmay oxirgi oʻnlik raqamini qaytaring.','abs(n)%10',[((-123,),3),((0,),0),((90,),0),((10**30+7,),7)])
lab('Mikrosekundli signal','sekund','Sekundlarda berilgan float vaqtni 1e6 ga koʻpaytirib mikrosekundlarda float qaytaring.','sekund*1e6',[((0.0,),0.0),((0.5,),500000.0),((0.000002,),2.0),((1.25,),1250000.0)])
lab('Nuqtaning gorizontal oʻqi','z','Kompleks nuqtaning haqiqiy qismini float sifatida qaytaring.','z.real',[((3+4j,),3.0),((-2+1j,),-2.0),((5j,),0.0),((0j,),0.0)])
lab('Nuqtaning vertikal oʻqi','z','Kompleks nuqtaning mavhum qismini float sifatida qaytaring.','z.imag',[((2-3j,),-3.0),((4j,),4.0),((3+0j,),0.0),((-1-0.5j,),-0.5)])
lab('Minimal avtobuslar','odam, joy','Hamma odam uchun zarur eng kam avtobus sonini int qilib toping. Odamlar soni manfiy emas, joy musbat.','(odam+joy-1)//joy',[((0,5),0),((10,5),2),((11,5),3),((10**18+1,10),100000000000000001)])
lab('Manfiy bekatning zonasi','x, kenglik','Kengligi musbat zonalar 0 dan har ikki yoqqa davom etadi. k-zona k*kenglik dan boshlanadi, keyingi chegara unga kirmaydi. Butun x uchun zona indeksini toping.','x//kenglik',[((-1,5),-1),((-5,5),-1),((-6,5),-2),((10,5),2)])
lab('Sutkalik soat aylanishi','soat, farq','0..23 oraligʻidagi soatga ishorali butun farqni qoʻshing. Yangi soatni 0..23 oraligʻida qaytaring.','(soat+farq)%24',[((23,2),1),((0,-1),23),((5,48),5),((2,-29),21)])
lab('Taymerning uch koʻrsatkichi','s','Manfiy boʻlmagan butun sekundni (toʻliq soat, qolgan daqiqa, qolgan sekund) kortejiga ajrating.','(s//3600,s%3600//60,s%60)',[((0,),(0,0,0)),((3599,),(0,59,59)),((3600,),(1,0,0)),((7322,),(2,2,2))])
lab('Butun raqamning kengligi','n','Butun sonning oʻnlik raqamlari sonini qaytaring. Minus ishorasi hisoblanmaydi.','len(str(abs(n)))',[((0,),1),((-10,),2),((999,),3),((10**25,),26)])
lab('Nuqtani kompleks yozish','x, y','Ikki haqiqiy koordinatadan x+yj koʻrinishidagi kompleks son tuzing.','complex(x,y)',[((3,4),3+4j),((-2,0),-2+0j),((0,-3),-3j),((1.5,-0.5),1.5-0.5j)])
lab('Koʻzgudagi nuqta','z','Nuqtani haqiqiy oʻqqa nisbatan akslantiring. Kompleks qiymat qaytaring.','z.conjugate()',[((2+3j,),2-3j),((-1-2j,),-1+2j),((5j,),-5j),((3+0j,),3+0j)])
lab('Markazdan radius','z','Kompleks koordinataning markazdan masofasini float qilib qaytaring.','abs(z)',[((3+4j,),5.0),((-5+12j,),13.0),((0j,),0.0),((-2.5j,),2.5)])
lab('Yetkazish siljishi','bosh, oxir','Yoʻl boshidan oxirigacha siljishni kompleks son sifatida qaytaring.','oxir-bosh',[((1+2j,4+6j),3+4j),((2j,2j),0j),((3+0j,-2j),-3-2j),((-1j,1j),2j)])
lab('Oʻlchovlar orasidagi markaz','a, b','Son oʻqida ikki oʻlchovning oʻrta nuqtasini float shaklida qaytaring.','(a+b)/2',[((-2,3),0.5),((4,4),4.0),((-6,-2),-4.0),((0.25,0.75),0.5)])
lab('Manfiy koordinatani ajratish','x, qadam','Butun x ni k*qadam+r koʻrinishida ajrating. qadam musbat va 0<=r<qadam. (k,r) ni qaytaring.','divmod(x,qadam)',[((-7,3),(-3,2)),((-6,3),(-2,0)),((0,4),(0,0)),((13,5),(2,3))])
lab('Qoldiqdan avvalgi chegara','x, qadam','Butun x dan oshmaydigan, musbat qadamga karrali eng yaqin qiymatni qaytaring.','x-x%qadam',[((-1,4),-4),((9,4),8),((0,3),0),((-8,4),-8)])
lab('Raqamlar oynasidagi oʻnlik','n','Butun n ning oʻngdan ikkinchi raqamini toping. Bir xonali son uchun 0. Ishorani hisobga olmang.','abs(n)//10%10',[((-708,),0),((9,),0),((83,),8),((1029,),2)])
lab('Millimetrdagi oʻlchov farqi','a, b','Metrlarda berilgan a va b orasidagi mutlaq farqni millimetrga oʻtkazing. Eng yaqin butunga round bilan yaxlitlang.','round(abs(a-b)*1000)',[((1,1.125),125),((0,0),0),((-0.25,0.5),750),((0,0.0625),62)])
lab('Aniqlik chegarasidagi juftlik','a, b, eps','Ikki haqiqiy oʻlchovning mutlaq farqi manfiy boʻlmagan eps dan oshmasa True qaytaring.','abs(a-b)<=eps',[((0.1+0.2,0.3,1e-12),True),((1,1.25,0.25),True),((1,1.5,0.25),False),((0.1+0.2,0.3,0),False)])
lab('Kvadrat plitkaning eng uzun tomoni','n','n ta birlik katakdan tuziladigan eng katta toʻliq kvadratning tomonini butun qiymatda bering. math.isqrt butun kvadrat ildizni hisoblaydi.','math.isqrt(n)',[((0,),0),((15,),3),((16,),4),((10**32-1,),9999999999999999)])
lab('Chorak burilish','z','Tekislikdagi nuqtani markaz atrofida soat miliga teskari 90° burang. (x,y) nuqta (−y,x) ga oʻtadi. Natija kompleks son.','1j*z',[((3+4j,),-4+3j),((-2j,),2+0j),((-1+0j,),-1j),((0j,),0j)])
lab('Ikki manzil orasidagi masofa','a, b','Ikki kompleks koordinata orasidagi toʻgʻri chiziqli masofani float sifatida bering.','abs(b-a)',[((1+1j,4+5j),5.0),((3j,3j),0.0),((-3j,1j),4.0),((-1-2j,4+10j),13.0)])
lab('Ikki manzilning oʻrta nuqtasi','a, b','Kompleks tekislikdagi ikki manzil orasidagi kesmaning oʻrta nuqtasini kompleks son qilib qaytaring.','(a+b)/2',[((1+1j,3+5j),2+3j),((-1j,1j),0j),((0j,1+1j),0.5+0.5j),((-4+2j,-2+4j),-3+3j)])
lab('Belgilangan markaz atrofida burish','z, markaz','z nuqtani berilgan markaz atrofida soat miliga teskari 90° burang. Avval markazga nisbatan siljishni oling, uni 1j ga koʻpaytiring, keyin markazni qayta qoʻshing. Kompleks natija qaytaring.','markaz+(z-markaz)*1j',[((3+2j,1+2j),1+4j),((2j,2j),2j),((0j,1+0j),1-1j),((-1-2j,-1-1j),-1j)])
