# Percorrer uma lista de nomes,
# e incluir nessa lista o número da execução, começando em 1,
# mostrar o nome que está sendo executado e separadores para organizar

tinturas = ['Majirel', 'Igora', 'Wella', 'Keune', 'Cadiveu', 'Koleston', 'Loreal', 'Alfaparf']

# Procurando saber quantos nomes existem nessa lista
print('Total de tinturas que tem no salão:', len(tinturas))  # 8

# Sabendo as posições
print('Primeira tintura de cabelo é:', tinturas[0])  # Majirel

# Descobrindo se tem Igora na lista
print('Tem Igora?', 'igora' in tinturas)  # False, pois escrevi minúsculo

# Ajustando a questão de minúsculo e maiúsculo
maiusculas = [t.upper() for t in tinturas]
print('Maiúsculas:', maiusculas)

# Buscando ignorando maiúsculo/minúsculo
print('Tem Igora? (corrigido):', 'IGORA' in maiusculas)  # True

# Outra forma: sem criar lista nova, usando any()  (equivalente ao .some() do JS)
print('Tem igora? (any):', any(item.upper() == 'IGORA' for item in tinturas))  # True

# Após saber que tem Igora na lista, quero saber a posição dela com .index()
print('Posição da Igora:', tinturas.index('Igora'))  # 1

"""
  Percorre cada tintura da lista usando enumerate().
  Para cada item exibe:
  - o número da execução (começando em 1, por isso index + 1)
  - o nome da tintura
  - um separador para organizar a leitura no terminal

  enumerate() retorna o índice e o valor ao mesmo tempo
  Equivalente ao forEach((tintura, index) => ...) do JS
"""
print('=============================')
for index, tintura in enumerate(tinturas):
    print(f'Execução {index + 1}: {tintura}')
    print('-----------------------------')

"""
Usamos f-strings para embutir variáveis diretamente em strings.

    Sem f-string → concatena com +
    print('Execução ' + str(index + 1) + ': ' + tintura)

    Com f-string → usa {} para embutir direto
    print(f'Execução {index + 1}: {tintura}')

Dentro do {} você pode colocar qualquer expressão Python:
    print(f'Resultado: {2 + 2}')                         # Resultado: 4
    print(f'Nome em maiúsculo: {tintura.upper()}')       # MAJIREL
    print(f'É o último? {index == len(tinturas) - 1}')  # True/False
"""
