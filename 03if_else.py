# If / Else em Python
# Controla o fluxo do programa com base em condições

idade = 20
saldo = 150
usuario = 'admin'

# If simples
if idade >= 18:
    print('Maior de idade')

# If / Else
if saldo >= 100:
    print('Saldo suficiente para compra')
else:
    print('Saldo insuficiente')

# If / Elif / Else  (elif = else if do JS)
if idade < 13:
    print('Criança')
elif idade < 18:
    print('Adolescente')
elif idade < 60:
    print('Adulto')
else:
    print('Idoso')

# Operadores de comparação
# ==   igual
# !=   diferente
# >    maior que
# <    menor que
# >=   maior ou igual
# <=   menor ou igual
# Atenção: Python não tem == e === como o JS.
# O == do Python já compara valor E tipo, então '5' == 5 é False por padrão.

print('5 == "5":', 5 == '5')   # False  (Python não converte tipos automaticamente)
print('5 == 5:', 5 == 5)       # True

# Operadores lógicos
# and  -> && do JS
# or   -> || do JS
# not  -> !  do JS

if idade >= 18 and saldo >= 100:
    print('Pode realizar a compra')

if usuario == 'admin' or usuario == 'gerente':
    print('Acesso permitido')

# Ternário: valor_se_verdadeiro if condição else valor_se_falso
# JS:     condição ? valorVerdadeiro : valorFalso
# Python: valorVerdadeiro if condição else valorFalso
status = 'maior de idade' if idade >= 18 else 'menor de idade'
print('Status:', status)

# Switch -> match/case (Python 3.10+)
dia = 3
match dia:
    case 1:
        print('Segunda-feira')
    case 2:
        print('Terça-feira')
    case 3:
        print('Quarta-feira')
    case _:             # _ é o default
        print('Outro dia')

# Alternativa com if/elif (funciona em todas as versões do Python):
# if dia == 1:
#     print('Segunda-feira')
# elif dia == 2:
#     print('Terça-feira')
# elif dia == 3:
#     print('Quarta-feira')
# else:
#     print('Outro dia')
