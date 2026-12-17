
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

# 1. Ler os dados
df = pd.read_csv("arquivos/pedidos_prontos.csv")

# 2. Calcular o faturamento por pedido
df["faturamento"] = df["qtd"] * df["preco"]

# 3. Agrupar o faturamento por categoria
faturamento_categoria = (
    df.groupby("categoria")["faturamento"]
    .sum()
    .sort_values(ascending=False)
)

# 4. Identificar a categoria com maior faturamento
maior_categoria = faturamento_categoria.idxmax()

# 5. Definir cores das barras
cores = [
    "#2E86AB" if categoria == maior_categoria else "#A9C9D8"
    for categoria in faturamento_categoria.index
]

# 6. Criar o gráfico
fig, ax = plt.subplots(figsize=(10, 6))

barras = ax.bar(
    faturamento_categoria.index,
    faturamento_categoria.values,
    color=cores
)

# 7. Formatar os valores do eixo Y em reais
def formatar_reais(valor, pos):
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

ax.yaxis.set_major_formatter(FuncFormatter(formatar_reais))

# 8. Adicionar título e rótulos
ax.set_title(
    "Faturamento por Categoria",
    fontsize=16,
    fontweight="bold",
    pad=20
)

ax.set_xlabel("Categoria", fontsize=12)
ax.set_ylabel("Faturamento (R$)", fontsize=12)

# 9. Destacar a maior categoria com uma anotação
indice_maior = faturamento_categoria.index.get_loc(maior_categoria)
valor_maior = faturamento_categoria.iloc[indice_maior]

ax.annotate(
    "Maior faturamento",
    xy=(indice_maior, valor_maior),
    xytext=(0, 12),
    textcoords="offset points",
    ha="center",
    fontweight="bold",
    color="#2E86AB"
)

# 10. Ajustes visuais
ax.grid(axis="y", linestyle="--", alpha=0.4)
ax.set_axisbelow(True)

plt.tight_layout()

# 11. Salvar a imagem com resolução de 150 dpi
plt.savefig("categoria.png", dpi=150, bbox_inches="tight")

# 12. Exibir o gráfico
plt.show()
