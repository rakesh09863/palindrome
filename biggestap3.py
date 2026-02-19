a=int(input('enter the 1st number:'))
b=int(input('enter the 2st number:'))
c=int(input('enter the 3rd number:'))
if a==b==c:
    print('all are equal')
res = a if  a>=b and a>=c else b if b>=a and b>=c else c
print('max({},{},{})={}'.format(a,b,c,res))
print('-'*50)
a=int(input('enter the 1st number:'))
b=int(input('enter the 2st number:'))
c=int(input('enter the 3rd number:'))
if a==b==c:
    print('all are equal')
elif a>=b and a>=c:
    print('max={}'.format(a))
elif b>=a and b>=c:
    print('max={}'.format(b))
else:
    print('max=',c)