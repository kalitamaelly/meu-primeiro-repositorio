
import pandas as pd

# 1. Ler o arquivo CSV
df = pd.read_csv("vendas.csv")

# 2. Criar a coluna total
df["total"] = df["quantidade"] * df["preco"]

# 3. Agrupar por categoria e calcular os indicadores
resumo = df.groupby("categoria").agg(
    total_vendido=("total", "sum"),
    itens_vendidos=("quantidade", "sum"),
    preco_medio=("preco", "mean")
)

# 4. Ordenar do maior total vendido para o menor
resumo = resumo.sort_values(
    by="total_vendido",
    ascending=False
)

# 5. Salvar o resumo em CSV
resumo.to_csv("resumo_categorias.csv")

print(resumo)
