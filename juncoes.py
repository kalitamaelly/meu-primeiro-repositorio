
import pandas as pd

# 1. Ler os arquivos CSV
pedidos = pd.read_csv("pedidos.csv")
produtos = pd.read_csv("produtos.csv")
clientes = pd.read_csv("clientes.csv")


# 2. Unir pedidos com produtos
pedidos_produtos = pedidos.merge(
    produtos,
    on="id_produto",
    how="left",
    validate="m:1"
)

print("Quantidade de pedidos:", len(pedidos))
print("Após unir com produtos:", len(pedidos_produtos))


# 3. Unir o resultado com clientes
pedidos_completos = pedidos_produtos.merge(
    clientes,
    on="id_cliente",
    how="left",
    indicator=True
)

# Contar pedidos sem cliente correspondente
sem_cliente = pedidos_completos[
    pedidos_completos["_merge"] == "left_only"
]

print("\nPedidos sem cliente:", len(sem_cliente))


# 4. Calcular total e lucro
pedidos_completos["total"] = (
    pedidos_completos["qtd"] * pedidos_completos["preco"]
)

pedidos_completos["lucro"] = (
    pedidos_completos["total"]
    - (pedidos_completos["qtd"] * pedidos_completos["custo"])
)


# 5. Calcular o lucro por categoria
lucro_categoria = (
    pedidos_completos
    .groupby("categoria")["lucro"]
    .sum()
    .sort_values(ascending=False)
)

print("\nLucro por categoria:")
print(lucro_categoria.round(2))


# 6. Mostrar uma prévia do resultado
print("\nPrévia dos pedidos completos:")
print(pedidos_completos.head())
