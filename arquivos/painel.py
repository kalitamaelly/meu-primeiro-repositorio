
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

# 1. Ler os dados
df = pd.read_csv("arquivos/pedidos_prontos.csv")

# 2. Preparar as informações
df["data"] = pd.to_datetime(df["data"])
df["mes"] = df["data"].dt.to_period("M").astype(str)

df["faturamento"] = df["qtd"] * df["preco"]

# 3. Agrupar o faturamento
faturamento_mes = df.groupby("mes")["faturamento"].sum()
faturamento_categoria = df.groupby("categoria")["faturamento"].sum()
faturamento_canal = df.groupby("canal")["faturamento"].sum()

# 4. Criar função para formatar valores em reais
def formatar_reais(valor, pos):
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

# 5. Criar painel com 4 espaços
fig, axs = plt.subplots(2, 2, figsize=(14, 9))

# 6. Primeiro gráfico: faturamento por mês
axs[0, 0].plot(
    faturamento_mes.index,
    faturamento_mes.values,
    marker="o",
    color="#2878A5"
)

axs[0, 0].set_title("Faturamento por Mês")
axs[0, 0].set_xlabel("Mês")
axs[0, 0].set_ylabel("Faturamento (R$)")
axs[0, 0].yaxis.set_major_formatter(FuncFormatter(formatar_reais))
axs[0, 0].tick_params(axis="x", rotation=45)
axs[0, 0].grid(alpha=0.3)

# 7. Segundo gráfico: faturamento por categoria
axs[0, 1].bar(
    faturamento_categoria.index,
    faturamento_categoria.values,
    color="#55A868"
)

axs[0, 1].set_title("Faturamento por Categoria")
axs[0, 1].set_xlabel("Categoria")
axs[0, 1].set_ylabel("Faturamento (R$)")
axs[0, 1].yaxis.set_major_formatter(FuncFormatter(formatar_reais))

# 8. Terceiro gráfico: faturamento por canal
axs[1, 0].bar(
    faturamento_canal.index,
    faturamento_canal.values,
    color="#DD8452"
)

axs[1, 0].set_title("Faturamento por Canal")
axs[1, 0].set_xlabel("Canal")
axs[1, 0].set_ylabel("Faturamento (R$)")
axs[1, 0].yaxis.set_major_formatter(FuncFormatter(formatar_reais))

# 9. Quarto espaço: resumo geral
axs[1, 1].axis("off")

faturamento_total = df["faturamento"].sum()
quantidade_pedidos = len(df)
ticket_medio = faturamento_total / quantidade_pedidos

axs[1, 1].text(
    0.5, 0.75,
    "RESUMO GERAL",
    ha="center",
    fontsize=16,
    fontweight="bold"
)

axs[1, 1].text(
    0.5, 0.55,
    f"Faturamento total:\n{formatar_reais(faturamento_total, 0)}",
    ha="center",
    fontsize=14
)

axs[1, 1].text(
    0.5, 0.30,
    f"Quantidade de pedidos: {quantidade_pedidos}\n"
    f"Ticket médio: {formatar_reais(ticket_medio, 0)}",
    ha="center",
    fontsize=12
)

# 10. Título geral do painel
fig.suptitle(
    "Painel de Análise de Faturamento",
    fontsize=20,
    fontweight="bold"
)

# 11. Ajustar espaçamentos
plt.tight_layout(rect=[0, 0, 1, 0.95])

# 12. Salvar a imagem
plt.savefig("painel.png", dpi=150, bbox_inches="tight")

# 13. Mostrar o painel
plt.show()
