import re

ops = ['++','--','==','!=','>=','<=','&&','||','+','-','*','/','=','>','<']

exp = input("Enter expression: ")

tokens = re.findall(r'\+\+|--|==|!=|>=|<=|&&|\|\||[+\-*/=<>]|\w+', exp)

for t in tokens:
    if t in ops:
        print(t, "--> Operator")
    else:
        print(t, "--> Operand")