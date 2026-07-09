# Variáveis em Python
# Python não tem var, let ou const como no JS, apenas atribuição direta
# Por convenção, constantes são escritas em MAIÚSCULAS (só convenção, não é forçado pela linguagem)

# String
nome = 'Maria'
cidade = 'São Paulo'
PAIS = 'Brasil'  # convenção para constante

# Number (int e float)
idade = 23
ano_nascimento = 2001
altura = 1.65  # float

# Boolean (True/False com letra maiúscula em Python)
ativo = True
logado = False

# None (equivalente ao null/undefined do JS)
endereco = None
telefone = None

# Exibindo no terminal
print('Nome:', nome)
print('Cidade:', cidade)
print('País:', PAIS)
print('Idade:', idade)
print('Ativo:', ativo)
print('Tipo de nome:', type(nome))     # <class 'str'>
print('Tipo de idade:', type(idade))   # <class 'int'>
print('Tipo de ativo:', type(ativo))   # <class 'bool'>

# Tipagem dinâmica: a variável pode mudar de tipo
x = 10
print(type(x))   # <class 'int'>
x = 'texto'
print(type(x))   # <class 'str'>

# f-string (equivalente ao template literal do JS com `${}`)
print(f'Olá, {nome}! Você tem {idade} anos e mora em {cidade}.')

# Para rodar no terminal: python 01variaveis.py
