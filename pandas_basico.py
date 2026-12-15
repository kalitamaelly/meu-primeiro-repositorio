import pandas as pd

# 1. Criando uma Series com notas de 4 colegas
notas = pd.Series({
    "Ana": 8.5,
    "João": 7.0,
    "Maria": 9.5,
    "Pedro": 8.0
})

print("Notas dos colegas:")
print(notas)

# Calculando a média
media = notas.mean()
print("\nMédia das notas:", media)

# Descobrindo quem tem a maior nota
maior_nota = notas.idxmax()
print("Quem tem a maior nota:", maior_nota)
print("Valor da maior nota:", notas.max())

# 2. Criando um DataFrame com 5 filmes
dados = {
    "Titulo": ["Titanic",
               "Interestelar",
               "Matrix",
               "Avatar",
               "O Poderoso Chefão"],
"ano": [1997, 2014, 1999, 2009, 1972],
"nota": [7.9, 9.8, 8.7, 8.7, 7.2]
}
filmes = pd.DataFrame(dados)

print("\nDataFrame completo:")
print(filmes)

# 3. Imprimindo uma coluna
print("\nTitulos dos filmes:")
print(filmes["Titulo"])

# 4. Imprimindo duas colunas
print("\nTitulos e notas:")
print(filmes[["Titulo", "nota"]])

# 5. Mostrando o tipo de dados de cada coluna
print("\nTipos de dados:")
print(filmes.dtypes)
