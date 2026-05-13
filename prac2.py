import re

keywords = ["int", "float", "if", "else", "return"]

print("Enter code (type END to stop):")

code = ""
while True:
    line = input()
    if line == "END":
        break
    code += line + " "

tokens = re.findall(r'\w+|==|!=|<=|>=|[+\-*/=();{}]', code)

for t in tokens:
    if t in keywords:
        print("KEYWORD :", t)
    elif t.isdigit():
        print("NUMBER :", t)
    elif re.match(r'[A-Za-z_]\w*', t):
        print("IDENTIFIER :", t)
    else:
        print("OPERATOR/SYMBOL :", t)

print("Total Tokens =", len(tokens))