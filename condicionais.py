
import pandas as pd
import numpy as np

# Importar o DataFrame da atividade anterior
from transformacoes import df

# 1. Criar pedido_grande com np.where()
df["pedido_grande"] = np.where(
    df["qtd"] >= 3,
    "Grande",
    "Pequeno"
)

# 2. Criar perfil com np.select()
condicoes = [
    df["avaliacao"] >= 4,
    df["avaliacao"] == 3,
    df["avaliacao"] <= 2
]

resultados = [
    "Positivo",
    "Neutro",
    "Negativo"
]

df["perfil"] = np.select(
    condicoes,
    resultados,
    default="sem nota"
)

# 3. Criar taxa_entrega com .loc[]
df["taxa_entrega"] = "Não informado"

df.loc[
    df["tempo_entrega_min"] <= 30,
    "taxa_entrega"
] = "Até 30 minutos"

df.loc[
    df["tempo_entrega_min"] > 30,
    "taxa_entrega"
] = "Acima de 30 minutos"

# 4. Criar faixa_tempo com pd.cut()
df["faixa_tempo"] = pd.cut(
    df["tempo_entrega_min"],
    bins=[0, 20, 30, 45, np.inf],
    labels=[
        "Até 20 min",
        "21 a 30 min",
        "31 a 45 min",
        "Acima de 45 min"
    ],
    include_lowest=True
)

# 5. Conferir os resultados
print("\nPedidos grandes:")
print(df["pedido_grande"].value_counts())

print("\nPerfil dos clientes:")
print(df["perfil"].value_counts())

print("\nClassificação da entrega:")
print(df["taxa_entrega"].value_counts())

print("\nFaixas de tempo:")
print(df["faixa_tempo"].value_counts())

# Exibir as primeiras linhas
print("\nTabela final:")
print(df.head(10))
