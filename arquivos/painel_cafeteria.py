
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter


# Função para formatar valores em reais
def formatar_reais(valor, pos):
    return (
        f"R$ {valor:,.2f}"
        .replace(",", "X")
        .replace(".", ",")
        .replace("X", ".")
    )


# Função principal para criar o painel
def criar_painel(base):

    # 1. Preparar os dados
    base = base.copy()

    base["data"] = pd.to_datetime(base["data"])
    base["mes"] = base["data"].dt.to_period("M").astype(str)

    base["faturamento"] = base["qtd"] * base["preco"]

    # 2. Agrupar os dados
    faturamento_mes = (
        base.groupby("mes")["faturamento"].sum()
    )

    faturamento_categoria = (
        base.groupby("categoria")["faturamento"]
        .sum()
        .sort_values(ascending=False)
    )

    faturamento_canal = (
        base.groupby("canal")["faturamento"]
        .sum()
        .sort_values(ascending=False)
    )

    pedidos_mes = base.groupby("mes").size()

    # 3. Definir uma paleta de cores consistente
    azul = "#264653"
    verde = "#2A9D8F"
    laranja = "#E9C46A"
    coral = "#E76F51"

    # 4. Criar os quatro gráficos
    fig, axs = plt.subplots(2, 2, figsize=(14, 10))

    # Gráfico 1: Faturamento por mês
    axs[0, 0].plot(
        faturamento_mes.index,
        faturamento_mes.values,
        marker="o",
        color=azul,
        linewidth=2
    )

    axs[0, 0].set_title("Faturamento por mês", fontweight="bold")
    axs[0, 0].set_xlabel("Mês")
    axs[0, 0].set_ylabel("Faturamento (R$)")
    axs[0, 0].yaxis.set_major_formatter(
        FuncFormatter(formatar_reais)
    )
    axs[0, 0].tick_params(axis="x", rotation=45)
    axs[0, 0].grid(axis="y", alpha=0.3)

    # Gráfico 2: Faturamento por categoria
    axs[0, 1].bar(
        faturamento_categoria.index,
        faturamento_categoria.values,
        color=verde
    )

    axs[0, 1].set_title("Faturamento por categoria", fontweight="bold")
    axs[0, 1].set_xlabel("Categoria")
    axs[0, 1].set_ylabel("Faturamento (R$)")
    axs[0, 1].yaxis.set_major_formatter(
        FuncFormatter(formatar_reais)
    )
    axs[0, 1].tick_params(axis="x", rotation=20)
    axs[0, 1].grid(axis="y", alpha=0.3)

    # Gráfico 3: Faturamento por canal
    axs[1, 0].bar(
        faturamento_canal.index,
        faturamento_canal.values,
        color=laranja
    )

    axs[1, 0].set_title("Faturamento por canal", fontweight="bold")
    axs[1, 0].set_xlabel("Canal de venda")
    axs[1, 0].set_ylabel("Faturamento (R$)")
    axs[1, 0].yaxis.set_major_formatter(
        FuncFormatter(formatar_reais)
    )
    axs[1, 0].grid(axis="y", alpha=0.3)

    # Gráfico 4: Quantidade de pedidos por mês
    axs[1, 1].plot(
        pedidos_mes.index,
        pedidos_mes.values,
        marker="o",
        color=coral,
        linewidth=2
    )

    axs[1, 1].set_title("Quantidade de pedidos por mês", fontweight="bold")
    axs[1, 1].set_xlabel("Mês")
    axs[1, 1].set_ylabel("Quantidade de pedidos")
    axs[1, 1].tick_params(axis="x", rotation=45)
    axs[1, 1].grid(axis="y", alpha=0.3)

    # 5. Título geral do painel
    fig.suptitle(
        "Painel de Análise da Cafeteria",
        fontsize=18,
        fontweight="bold",
        color=azul
    )

    # 6. Ajustar espaçamento
    plt.tight_layout(rect=[0, 0, 1, 0.96])

    # 7. Salvar o painel
    plt.savefig(
        "painel.png",
        dpi=150,
        bbox_inches="tight"
    )

    # 8. Exibir o painel
    plt.show()


# 9. Ler o arquivo CSV
base = pd.read_csv("arquivos/pedidos_prontos.csv")

# 10. Executar a função
criar_painel(base)
