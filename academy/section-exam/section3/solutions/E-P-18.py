a=int(input())
b=int(input())
x=a|b
print(((x&85)<<1)|((x&170)>>1))