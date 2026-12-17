
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# PASSO 1: LEITURA DOS ARQUIVOS


pedidos = pd.read_csv("pedidos.csv")
produtos = pd.read_csv("produtos.csv")



# PASSO 2: JUNÇÃO DOS DADOS


base = pedidos.merge(
    produtos,
    on="id_produto",
    how="left",
    validate="m:1"
)

print("\nJUNÇÃO DOS DADOS")
print("Quantidade de pedidos:", len(pedidos))
print("Quantidade após o merge:", len(base))


# PASSO 3: VISÃO GERAL DA BASE


print("\nSHAPE")
print(base.shape)

print("\nHEAD")
print(base.head())

print("\nNFO")
base.info()

print("\nDESCRIBE")
print(base.describe())



# PASSO 4: PROPORÇÃO DE VALORES NULOS


print("\nPROPORÇÃO DE NULOS")

proporcao_nulos = (
    base.isnull()
    .mean()
    .sort_values(ascending=False)
)

print(proporcao_nulos)

quantidade_nulos = base.isnull().sum()
print("\nQuantidade de nulos por coluna:")
print(quantidade_nulos)



# PASSO 5: REGISTROS DUPLICADOS


print("\nDUPLICADOS")

duplicados = base.duplicated().sum()
print("Total de linhas duplicadas:", duplicados)


# PASSO 6: VALORES DISTINTOS DE CANAL


print("\nCANAIS DE VENDA")

canais = base["canal"].unique()
print(canais)

print("\nQuantidade de registros por canal:")
print(base["canal"].value_counts(dropna=False))


# PASSO 7: INVESTIGAÇÃO DOS DADOS


base["data"] = pd.to_datetime(base["data"])

# Identificação de valores extremos no tempo de entrega
tempos = base["tempo_entrega_min"].dropna()

q1_tempo = tempos.quantile(0.25)
q3_tempo = tempos.quantile(0.75)
iqr_tempo = q3_tempo - q1_tempo

limite_inferior = q1_tempo - 1.5 * iqr_tempo
limite_superior = q3_tempo + 1.5 * iqr_tempo

tempos_sem_extremos = tempos[
    (tempos >= limite_inferior) &
    (tempos <= limite_superior)
]

quantidade_extremos = len(tempos) - len(tempos_sem_extremos)

print("\nTEMPO DE ENTREGA")
print("Registros com tempo informado:", len(tempos))
print("Média:", tempos.mean())
print("Mediana:", tempos.median())
print("Menor tempo:", tempos.min())
print("Maior tempo:", tempos.max())
print("Quantidade de valores extremos:", quantidade_extremos)

# Investigação da quantidade por pedido
print("\nQUANTIDADE POR PEDIDO")
print(base["qtd"].describe())

print("Pedidos com quantidade negativa:", (base["qtd"] < 0).sum())

# Padronização dos canais apenas para investigação
canais_padronizados = (
    base["canal"]
    .astype("string")
    .str.strip()
    .str.lower()
)

print("\nCANAIS APÓS PADRONIZAÇÃO PARA ANÁLISE")
print(canais_padronizados.value_counts())



# PREPARAÇÃO DOS GRÁFICOS


os.makedirs("graficos", exist_ok=True)

azul = "#264653"
verde = "#2A9D8F"
laranja = "#E9C46A"


# GRÁFICO 1: HISTOGRAMA DO TEMPO DE ENTREGA


fig, axs = plt.subplots(1, 2, figsize=(14, 5))

sns.histplot(
    tempos,
    bins=15,
    color=azul,
    ax=axs[0]
)

axs[0].set_title("Tempo de entrega com extremos")
axs[0].set_xlabel("Tempo de entrega (minutos)")
axs[0].set_ylabel("Quantidade de pedidos")

sns.histplot(
    tempos_sem_extremos,
    bins=15,
    color=verde,
    ax=axs[1]
)

axs[1].set_title("Tempo de entrega sem extremos")
axs[1].set_xlabel("Tempo de entrega (minutos)")
axs[1].set_ylabel("Quantidade de pedidos")

fig.suptitle("Distribuição do tempo de entrega", fontsize=16)
plt.tight_layout()

plt.savefig(
    "graficos/01_histograma_tempo.png",
    dpi=150,
    bbox_inches="tight"
)

# O QUE VI:
# Existem poucos valores extremos, mas eles aumentam a média
# do tempo de entrega em relação à mediana.
#
# O QUE FARIA:
# Investigaria os registros extremos para verificar se representam
# atrasos reais ou erros de preenchimento.


# GRÁFICO 2: BOXPLOT DA QUANTIDADE

fig, ax = plt.subplots(figsize=(8, 5))

sns.boxplot(
    y=base["qtd"],
    color=laranja,
    ax=ax
)

ax.set_title("Distribuição da quantidade por pedido")
ax.set_xlabel("Pedidos")
ax.set_ylabel("Quantidade de itens")

plt.tight_layout()

plt.savefig(
    "graficos/02_boxplot_quantidade.png",
    dpi=150,
    bbox_inches="tight"
)

# O QUE VI:
# A mediana é de 1 unidade e 75% dos pedidos possuem até 2 unidades.
# Existem valores atípicos, incluindo quantidades negativas
# e quantidades muito elevadas.
#
# O QUE FARIA:
# Investigaria os registros com quantidade negativa e os pedidos
# muito grandes antes de decidir como tratá-los.


# GRÁFICO 3: PEDIDOS POR DIA DA SEMANA


dias = [
    "Segunda", "Terça", "Quarta", "Quinta",
    "Sexta", "Sábado", "Domingo"
]

base["dia_semana"] = base["data"].dt.day_of_week.map(
    lambda numero: dias[numero]
)

fig, ax = plt.subplots(figsize=(10, 5))

sns.countplot(
    data=base,
    x="dia_semana",
    order=dias,
    color=verde,
    ax=ax
)

ax.set_title("Quantidade de pedidos por dia da semana")
ax.set_xlabel("Dia da semana")
ax.set_ylabel("Quantidade de pedidos")

plt.tight_layout()

plt.savefig(
    "graficos/03_pedidos_por_dia.png",
    dpi=150,
    bbox_inches="tight"
)

print("\nPEDIDOS POR DIA DA SEMANA")
print(base["dia_semana"].value_counts().reindex(dias))

# O QUE VI:
# Domingo possui a maior quantidade de pedidos, seguido por sábado
# e sexta-feira. Terça e quinta apresentam os menores volumes.
#
# O QUE FARIA:
# Investigaria a necessidade de reforçar equipe e estoque
# durante os finais de semana.


# EXIBIÇÃO DOS GRÁFICOS
plt.show()
