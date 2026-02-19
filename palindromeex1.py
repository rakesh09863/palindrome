a=input('enter the value:')
if a==a[::-1]:
    print('{} is a palindrome'.format(a))
else:
    print('not a palindrome')