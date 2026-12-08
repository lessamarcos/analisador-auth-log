import re

with open('auth.log') as arquivo:
    for linha in arquivo:
        if 'Failed password' in linha:
            print(linha)