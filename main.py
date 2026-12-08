import re

with open('auth.log') as arquivo:
    for linha in arquivo:
        if 'Failed password' in linha:
            achou = re.search(r'from (\d+\.\d+\.\d+\.\d+) port', linha)
            print(achou.group(1))