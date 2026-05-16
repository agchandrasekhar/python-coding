t=0
n=int(input('enter a no :'))
k=n
while n>0 :
    p=n%10
    s=1
    for x in range (1,p+1):
        s=s*x
    t=t+s
    n=n//10
if k==t : print('it is a strong no')
else: print('it is not a strong no')       