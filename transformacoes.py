
import pandas as pd

# 1. Ler o arquivo CSV
df = pd.read_csv("pedidos.csv")

# 2. Converter a coluna data para datetime
df["data"] = pd.to_datetime(df["data"])

# Criar colunas de mês e dia da semana
df["mes"] = df["data"].dt.month
df["dia_semana"] = df["data"].dt.day_of_week

# 3. Padronizar os canais
df["canal"] = df["canal"].str.strip().str.title()

# Conferir os canais
print("Quantidade de pedidos por canal:")
print(df["canal"].value_counts())

# 4. Criar coluna dia (seg a dom)
dias = {
    0: "seg",
    1: "ter",
    2: "qua",
    3: "qui",
    4: "sex",
    5: "sab",
    6: "dom"
}

df["dia"] = df["dia_semana"].map(dias)

# 5. Criar função para classificar o tempo de entrega
def classificar_entrega(tempo):
    if pd.isna(tempo):
        return "Não informado"
    elif tempo <= 30:
        return "Rápida"
    elif tempo <= 45:
        return "Normal"
    else:
        return "Demorada"

# Aplicar a função na coluna tempo_entrega_min
df["faixa_entrega"] = df["tempo_entrega_min"].apply(classificar_entrega)

# Exibir resultado
print("\nTabela transformada:")
print(df.head(10))

print("\nQuantidade por faixa de entrega:")
print(df["faixa_entrega"].value_counts())

# Conferir as novas colunas
print("\nColunas disponíveis:")
print(df.columns)
