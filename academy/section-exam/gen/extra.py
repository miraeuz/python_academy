"""Small, section-specific worked examples for concepts with few source exercises."""
def examples(i):
 expressions={
 7:["type(4+0.5)","isinstance(True,int)","type('4'*2)","type(8/2)","type(8//2)","type(None)","type(1+2j)","type((4,))","type({'narx':8})","type({2,3})","isinstance(7.0,int)","type([1]+[2])","type(4==4.0)","isinstance('25',str)","type(25).__name__"],
 8:["int('-8')+2","float('3.5')*2","str(4)+str(0)","bool('0')","round(2.5)","int(-7.9)","round(14.25,1)","str(float(8))","bool(int('0'))","int(True)+int(False)","float('-2')+0.5","int('09')*3","round(19/6,2)","bool(' ')","str(round(4.6))","int(float('3.9'))","float(True)","round(125,-1)","str(12).count('1')","int(0.9)+int(0.9)"],
 9:["27//4","27%4","-7//3","-7%3","2**3**2","(2**3)**2","abs(-15)+2","round(0.125,2)","divmod(25,6)","max(3,7,4)-min(3,7,4)","(4+2j).real","(8-3j).imag","(1+2j)+(2-1j)","3/2*4","10**6//1000","0.1+0.2==0.3","round(0.1+0.2,1)","17%10+17//10","12//5*5+12%5","abs(3-8)","2**-2","4+3*2","(4+3)*2","7.5//2","7.5%2","round(2.5)+round(3.5)","min(-1,0,4)","max(-2,-8)"],
 10:["bool('False')","None is None","bool([])","True+True","False==0","bool('')==bool(0)","3<=3","bool([0])","0 is None","type(None).__name__","bool(-1)","bool({})","int(True)*9"],
 11:["'Mirae'[1]","len('olma daraxti')","'on' in 'Python'","'A' in 'atlas'","'a' in 'atlas'","'maktab'[-2]","len('')","'kitob'[1]+'kitob'[-1]","len('a b')","'UZ' in 'uz'.upper()"],
 }
 if i==6:
  cases=[]
  for body in ["print(son)","son=4\nprint(son)","global son\nson=son+3","global son\nson=2*son","son=1\nprint(son+2)","global son\nprint(son)\nson=0","print(son,son)","global son\nson,son2=3,4","son='A'\nprint(son*2)","global son\nson=str(son)","son=8\nprint(son//3)","global son\nson+=1"]:
   inner=body.replace('\n','\n    ')
   for tail in ['kun()\nprint(son)','kun()\nkun()\nprint(son)']:
    cases.append('son=7\ndef kun():\n    '+inner+'\n'+tail)
  return cases
 return ['print('+e+')' for e in expressions.get(i,[])]

def scenarios(i,mode):
    exam=mode=='exam'
    scripts={
    2:["print(12+3,12*3,sep=' / ')","narx=4\nprint('Jami',narx+narx*2,end='!')"],
    3:["# Bir qutida 6 qalam\nprint(25//6,6*4)","quti=17//5 # to‘liq qutilar\nprint(quti*5,17-quti*5)"],
    5:["soat,daqiqa=divmod(int(input()),60)\nprint(soat,daqiqa)\nprint(daqiqa//5,daqiqa%5)","jami=int(input())\nsoat,daqiqa=jami//60,jami%60\nprint(str(soat),daqiqa,sep=':')"],
    8:["narx=float(input())\nprint(int(narx),round(narx,1))","x=int(input())\nprint(str(x+2),bool(x))"],
    9:["import math\nn=int(input())\nprint(math.floor(math.sqrt(n)),math.ceil(math.pi),math.gcd(n,8))\nprint(pow(2,3),len(str(n)),divmod(n,3),min(n,7),max(n,7))","import math\nn=int(input())\na,b=divmod(n,5)\nprint(max(a,b),min(a,b),pow(b,2),len(str(a)))\nprint(math.ceil(math.sqrt(n)),math.floor(math.pi),math.gcd(n,6))"],
    10:["def yetarli():\n    x=int(input())\n    print(sum([x>0,x<20]),x>0 and x<20)\nyetarli()","def tekshir():\n    yosh=int(input())\n    print(yosh>7 and yosh<60,sum([True,yosh==12]))\ntekshir()"],
    11:["s=input().lower()\nprint(s[:1],ord(s[0]),chr(65),len(s.encode()))","s=input()\nprint(chr(ord(s[-1])),s[::-1].lower(),len(s.encode('utf-8')))"],
    12:["s='maktab'\nprint(s[:3]==s[-3:])","s='alla'\nprint(s[::-1]==s,s[1:3])"],
    13:["s='  Ali  '\nprint(s.lstrip().count(' '),s.rstrip().startswith(' A'))\nprint(s.strip().isalpha() and s.strip().islower(),s.upper().isupper(),s.title())","s='  atlas  '\na=s.lstrip()\nb=s.rstrip()\nprint(a.startswith('at'),b.count(' '),a.title(),a.replace(' ','')==b)\nprint(s.strip().isalpha() and a.islower(),b.upper().isupper())"],
    14:["q=[]\nfor i in range(3):\n    q.append(f'A{i}')\nprint('-'.join(q))","a=[]\nfor son in range(1,4):\n    a.append(f'{son} kg')\nprint(' / '.join(a))"],
    15:["s='a-b'\nprint(f'{s.replace(chr(45),chr(32)).upper()}!')","x,chegara='uz_01',8\ny=x.replace('_','-')\nprint(f'{y.upper():>8}')"],
    16:["print('A\\n'+'-'*3)","s='\\t'+'#'\nprint(s*2,len(s))"]
    }
    if i not in scripts:return []
    s=scripts[i][0 if exam else 1]
    return [('Darsdagi amallarni birga qo‘llash',s,'12\n' if 'input()' in s else '',None)]
