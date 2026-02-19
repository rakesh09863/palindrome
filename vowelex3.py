a=input('enter the value:')
res='not a vowel' if set('aeiouAEIOU').isdisjoint(set(a)) else 'vowel'
print('{} is {}'.format(a,res))
print('-'*50)
b=input('enter the value:')
res='vowel' if set('aeiouAEIOU').intersection(set(a)) else 'not a vowel'
print('{} is {}'.format(a,res))