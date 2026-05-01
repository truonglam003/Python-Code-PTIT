s = input()
s = s.lower()
if len(s) > 2 and '.py' == s[len(s) - 3 : len(s)]: print('yes')
else: print('no')