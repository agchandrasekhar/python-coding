n=int(input('enter a number;'))
R=0
while n>0 :
    R=(R*10)+(n%10)
    n=n//10
    print('reverse no :',R)