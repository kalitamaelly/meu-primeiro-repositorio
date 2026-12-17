
import pandas as pd
import matplotlib.pyplot as plt

# 1. Ler o arquivo preparado
df = pd.read_csv("arquivos/pedidos_prontos.csv")

# Converter a coluna data para formato de data
df["data"] = pd.to_datetime(df["data"])

# Criar uma coluna com o mês
df["mes"] = df["data"].dt.to_period("M")


# 2. Gráfico de linha: quantidade de pedidos por mês
pedidos_por_mes = df.groupby("mes").size()

plt.figure(figsize=(10, 5))
plt.plot(
    pedidos_por_mes.index.astype(str),
    pedidos_por_mes.values,
    marker="o"
)

plt.title("Quantidade de pedidos por mês")
plt.xlabel("Mês")
plt.ylabel("Quantidade de pedidos")
plt.xticks(rotation=45)
plt.grid()
plt.tight_layout()
plt.show()


# 3. Gráfico de barras: faturamento por canal
df["faturamento"] = df["qtd"] * df["preco"]

faturamento_por_canal = df.groupby("canal")["faturamento"].sum()

plt.figure(figsize=(8, 5))
plt.bar(
    faturamento_por_canal.index,
    faturamento_por_canal.values
)

plt.title("Faturamento por canal")
plt.xlabel("Canal")
plt.ylabel("Faturamento (R$)")
plt.tight_layout()

# Salvar o gráfico antes de mostrar
plt.savefig("canal.png")

plt.show()


# 4. Gráfico de dispersão: preço contra quantidade
plt.figure(figsize=(8, 5))
plt.scatter(
    df["preco"],
    df["qtd"],
    alpha=0.6
)

plt.title("Relação entre preço e quantidade")
plt.xlabel("Preço (R$)")
plt.ylabel("Quantidade")
plt.grid()
plt.tight_layout()
plt.show()
