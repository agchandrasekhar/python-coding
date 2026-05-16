n=int(input('enter a no:'))
k=n
p=n
c=0
while n>0 :
    c=c+1
    n=n//10
t=0
while n>0 :
    t=t+((k%10)**c)
    k=k//10
if p==t : print ('it is a amstrong no',p)
else : print ('it is not a amstrong no',p)