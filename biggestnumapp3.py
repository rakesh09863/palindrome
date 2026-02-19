a=int(input('enter the 1st value:'))
b=int(input('enter the 2nd value:'))
c=int(input('enter the 3nd value:'))
res=a if a>=b and a>c else b if b>a and b>=c else c if c>=a and c>b else 'all are equal'
print('max({},{},{})={}'.format(a,b,c,res))