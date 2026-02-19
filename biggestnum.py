#find the biggest number and equality
a=int(input('enter the value:'))
b=int(input('enter the value:'))
if a>b:
    print('{} is bigger then {}'.format(a,b))
elif b>a:
    print('{} is bigger then {}'.format(b,a))
else:
    print('both are equal')
print('-'*50)
a=int(input('enter the first value:'))
b=int(input('enter the second value:'))
res=a if a>b else b if b>a else 'both are equal'
print('max({},{})={}',res)