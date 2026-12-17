
import pandas as pd

# 1. Ler os arquivos CSV
pedidos = pd.read_csv("pedidos.csv")
clientes = pd.read_csv("clientes.csv")

# 2. Juntar os pedidos com os dados dos clientes
df = pedidos.merge(
    clientes,
    on="id_cliente",
    how="left"
)

# 3. Preencher informações ausentes
df["nome"] = df["nome"].fillna("Cliente não cadastrado")
df["cidade"] = df["cidade"].fillna("Cidade não cadastrada")

# 4. Criar categoria de valor
df["categoria_valor"] = df["valor"].apply(
    lambda valor: "Alto" if valor > 500 else "Até 500"
)

# 5. Calcular o total vendido por cidade
total_cidade = df.groupby("cidade").agg(
    total_vendido=("valor", "sum")
)

# 6. Criar tabela de produto por cidade
resumo_produto_cidade = pd.pivot_table(
    df,
    index="produto",
    columns="cidade",
    values="valor",
    aggfunc="sum",
    fill_value=0
)

# 7. Salvar os relatórios em CSV
total_cidade.to_csv("total_por_cidade.csv")
resumo_produto_cidade.to_csv("produto_por_cidade.csv")

# 8. Exibir os resultados
print("\nDados completos:")
print(df)

print("\nTotal vendido por cidade:")
print(total_cidade)

print("\nTotal por produto e cidade:")
print(resumo_produto_cidade)
