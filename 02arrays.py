# Listas em Python (equivalente aos Arrays do JavaScript)
# Uma lista armazena múltiplos valores em uma única variável

# Criando listas
frutas = ['maçã', 'banana', 'laranja', 'uva']
numeros = [10, 20, 30, 40, 50]
misto = ['texto', 42, True, None]

# Acessando elementos (índice começa em 0)
print('Primeira fruta:', frutas[0])       # maçã
print('Segunda fruta:', frutas[1])        # banana
print('Última fruta:', frutas[-1])        # uva (índice negativo = do final)

# len() no lugar de .length do JS
print('Total de frutas:', len(frutas))    # 4

# Modificando elementos
frutas[1] = 'morango'
print('Após modificar:', frutas)

# Métodos principais
frutas.append('abacaxi')       # push()    -> append() em Python
print('Após append:', frutas)

frutas.pop()                   # pop()     -> igual ao JS, remove o último
print('Após pop:', frutas)

frutas.insert(0, 'limão')      # unshift() -> insert(0, valor) em Python
print('Após insert no início:', frutas)

frutas.pop(0)                  # shift()   -> pop(0) em Python
print('Após remover o primeiro:', frutas)

# Verificar se contém um elemento  (includes() -> operador 'in')
print('Tem maçã?', 'maçã' in frutas)

# Encontrar índice  (indexOf() -> .index())
print('Índice da laranja:', frutas.index('laranja'))

# Percorrer lista com for + enumerate()  (equivalente ao forEach do JS)
print('--- for com enumerate ---')
for index, fruta in enumerate(frutas):
    print(f'{index}: {fruta}')

# map -> list comprehension em Python
maiusculas = [fruta.upper() for fruta in frutas]
print('Maiúsculas:', maiusculas)

# filter -> list comprehension com condição
maiores_que_20 = [n for n in numeros if n > 20]
print('Maiores que 20:', maiores_que_20)

# find -> next() com generator expression (retorna None se não encontrar)
primeiro_30 = next((n for n in numeros if n >= 30), None)
print('Primeiro >= 30:', primeiro_30)
