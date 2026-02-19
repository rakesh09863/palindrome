a=input('enter the value:').lower()
if ('a'or'e'or'i'or'o'or'u') in a:
    print('{} is vowel'.format(a))
else:
    print('{} is not a vowel'.format(a))