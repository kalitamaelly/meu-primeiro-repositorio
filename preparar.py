
import pandas as pd
import numpy as np
import os


def preparar_pedidos(pedidos, produtos, clientes):

    # 1. Unir pedidos com produtos
    df = pedidos.merge(
        produtos,
        on="id_produto",
        how="left",
        validate="m:1"
    )

    # 2. Unir o resultado com clientes
    df = df.merge(
        clientes,
        on="id_cliente",
        how="left",
        validate="m:1"
    )

    # 3. Criar as colunas de classificação
    df = df.assign(
        pedido_grande=np.where(
            df["qtd"] >= 3,
            "Grande",
            "Pequeno"
        ),

        perfil=np.select(
            [
                df["avaliacao"] >= 4,
                df["avaliacao"] == 3,
                df["avaliacao"] <= 2
            ],
            [
                "Positivo",
                "Neutro",
                "Negativo"
            ],
            default="sem nota"
        )
    )

    return df


# 4. Ler os arquivos
pedidos = pd.read_csv("pedidos.csv")
produtos = pd.read_csv("produtos.csv")
clientes = pd.read_csv("clientes.csv")


# 5. Executar a função
pedidos_prontos = preparar_pedidos(
    pedidos,
    produtos,
    clientes
)


# 6. Criar a pasta de saída, caso não exista
os.makedirs("arquivos", exist_ok=True)


# 7. Salvar o resultado
pedidos_prontos.to_csv(
    "arquivos/pedidos_prontos.csv",
    index=False
)


# 8. Mostrar o resultado
print("Formato dos dados:", pedidos_prontos.shape)

print("\nPrévia dos pedidos preparados:")
print(pedidos_prontos.head())
