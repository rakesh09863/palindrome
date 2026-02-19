a=input('enter the value:').lower()
res='vowel word' if ('a' in a or'e' in a or'i' in a or'o' in a or'u' in a) else 'not a vowel word'
print('{} is {}'.format(a,res))