n=int(input('enter a number='))
s=0
a=1
while a < ((n//2)+1):
    if n%a==0:
        s=s+a
    a=a+1
if s==n : print('perfect no ')
else : print ('not a perfefct no')