# Loops em Python
# Repetem um bloco de código enquanto uma condição for verdadeira

# --- FOR com range ---
# Uso: quando se sabe o número de repetições
# range(1, 6) gera os números 1, 2, 3, 4, 5
print('--- for com range ---')
for i in range(1, 6):
    print('Iteração:', i)

# --- WHILE ---
# Uso: quando não se sabe quantas repetições serão necessárias
print('--- while ---')
contador = 0
while contador < 5:
    print('Contador:', contador)
    contador += 1

# --- Simulando DO WHILE ---
# Python não tem do-while. Simulamos com while True + break no final
print('--- simulando do while ---')
tentativas = 0
while True:
    print('Tentativa:', tentativas + 1)
    tentativas += 1
    if tentativas >= 3:
        break  # sai do loop após verificar a condição

# --- FOR em lista (equivalente ao for...of do JS) ---
print('--- for em lista ---')
linguagens = ['JavaScript', 'Python', 'Java']
for linguagem in linguagens:
    print('Linguagem:', linguagem)

# --- FOR em dicionário (equivalente ao for...in do JS) ---
# Dicionário em Python = Objeto {} do JS
print('--- for em dicionário ---')
usuario = {
    'nome': 'Ana',
    'idade': 25,
    'cidade': 'Curitiba'
}
for chave, valor in usuario.items():   # .items() retorna chave e valor juntos
    print(f'{chave}: {valor}')

# Percorrer só as chaves:
# for chave in usuario:
#     print(chave)

# --- BREAK e CONTINUE ---
print('--- break ---')
for i in range(10):
    if i == 5:
        break  # para o loop ao chegar em 5
    print(i)

print('--- continue ---')
for i in range(6):
    if i % 2 == 0:
        continue  # pula os números pares
    print('Ímpar:', i)
