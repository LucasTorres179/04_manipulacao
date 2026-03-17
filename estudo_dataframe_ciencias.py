import pandas as pd

# lista: Um coleção ordenada de elementos que podem ser de qualquer tipo.
lista_nomes = ['Ana', 'Lucas', 'Torres']
print ("Lista de Nomes: \n", lista_nomes)
print("Primeiro Elemento na lista: \n", lista_nomes[0])

# Dicionário: Estrutura composta de pares chave-valor.
dicionario_pessoa = {
    'nome': 'Ana',
    'idade': 19,
    'cidade': 'Campinas'
}
print("\nDicionário de uma pessoa: \n", dicionario_pessoa)
print("Atributo do Dicionário: \n", dicionario_pessoa.get('nome'))

# Lista de dicionários: Estrutura de dados que combina listas e dicionários.
dados = [
    {'nome': 'Ana', 'idade': 19, 'cidade': 'Campinas'},
    {'nome': 'Lucas', 'idade': 22, 'cidade': 'São Paulo'},
    {'nome': 'Torres', 'idade': 25, 'cidade': 'Rio de Janeiro'}
]

# DataFrame: Estrutura de dados bidimensional
df = pd.DataFrame(dados)
print('DataFrame \n', df)

# Selecionar coluna
print(df['nome'])

# Selecionar várias colunas
print(df[['nome', 'cidade']])

# Selecionar linhas pelo índice
print("Primeira linha \n", df.iloc[0])

# Adicionar nova coluna
df['Salário'] = [3000, 4500, 7665]

# Adicionar novo registro
df.loc[len(df)] = {
    'nome': 'Mariana',
    'idade': 28,
    'cidade': 'Belo Horizonte',
    'Salário': 5200
}
print('DataFrame atual \n', df)

# Removendo coluna
df.drop('Salário', axis=1, inplace=True)

#Filtrando pessoas com mais de 21 anos
filtro_idade  = df[df['idade'] >= 21]
print("Filtro \n", filtro_idade)

# Salvando o DataFrame em arquivo CSV
df.to_csv('dados.csv', index=False)

# Lendo o arquivo CSV
df_lido = pd.read_csv('dados.csv')
print ("\n Leitura do CSV \n", df_lido)