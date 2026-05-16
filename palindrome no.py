#Read any number and print whether it is a palindrome or not ?
# palindrome is a sequence taht remains the same when reversed. 
n=int(input('enter any number:'))
k=n
R=0
while n>0 :
    R=(R*10) + (n%10)
    n=n//10
    print('revese number =',R)
    if R==k:print('palindrome')
    else : print('not a palindrome')