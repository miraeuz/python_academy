focus={1:'Add Sub Mult Div FloorDiv Mod Pow',2:'Assign AugAssign Add Sub Mult FloorDiv Mod',3:'Eq NotEq Lt Gt LtE GtE',4:'And Or Not',5:'In NotIn Is IsNot',6:'BitAnd BitOr BitXor Invert LShift RShift',7:'IfExp Lt Eq Gt',8:'Add Sub Pow Mult USub Div',9:'Compare Lt LtE Gt GtE Eq',10:'And Or BoolOp'}
focus={k:v.split() for k,v in focus.items()}
expressions={
1:'a+b*c;a//b;a%b;a/b;a**c;(a+b)//c;a-b*c;-a//b;-a%b;a//b*b+a%b;(a%10)*10+a//10;a**c%b',
2:'+=b;-=c;*=b;//=c;%=b;**=c;+=b*c;-=a//b;*=b+c;//=b+c;%=b*c',
3:'a==b;a!=c;a>b;a<=b*c;a>=c+b;a<b**c;str(a)<str(b);a%b==0;a//b!=c;a+b==b+a',
4:'a>b and b>c;a<b or b>c;not a==b;not (a<b and b<c);a%b==0 or a%c==0;a>b and not b==c;not a or b;a and b or c',
5:"a in [b,c];a not in [a,b];str(c) in str(a);'a' not in 'Atlas';None is None;[a] is [a];[b] is not [b];a+b in [a,b,c];a%b not in [0,1]",
6:'a&b;a|b;a^b;~a;a<<c;a>>c;(a>>c)&1;a|1<<c;a & ~(1<<c);a ^ (1<<c);(a&b)==b;(a<<1)|1',
7:'a if a>b else b;c if a==b else a-b;0 if a<b else a%b;a+b if b<c else a+c;1 if a>0 else -1 if a<0 else 0;b if a%b==0 else c;(a if a<b else b)*c',
8:'-a**c;(-a)**c;a+b*c;(a+b)*c;a/b*c;a/(b*c);a**c**2;(a**c)**2;a-b+c;a-(b+c);a+b>c*b',
9:'c<=b<a;a>=b>=c;a>b==c;c<=a<=b*c;a!=b!=c;a>b<c;a==b<c;a>b>c+1;0<=a%b<b;c<a-b<=a',
10:"a and b;0 or a;0 and a//0;a or a//0;b and a//b;'' or str(c);[] and a;None or b or c;a>b and a-b;a<b or a%b;0 or b and c"
}
def examples(i):
    codes=[]
    for a,b,c in [(14,4,2),(3,3,1),(7,2,3),(1,5,2)]:
        for expr in expressions[i].split(';'):
            head=f'a, b, c = {a}, {b}, {c}\n'
            codes.append(head+('a '+expr+'\nprint(a)' if i==2 else 'print('+expr+')'))
    return codes
def scenarios(i,mode):return []
