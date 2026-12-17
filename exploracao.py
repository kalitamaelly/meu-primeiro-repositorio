
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Leitura dos dados
pedidos = pd.read_csv("pedidos.csv")

# 2. Preparação dos dados
pedidos["data"] = pd.to_datetime(pedidos["data"])

# Cria a coluna com o dia da semana
dias = [
    "Segunda", "Terça", "Quarta", "Quinta",
    "Sexta", "Sábado", "Domingo"
]

pedidos["dia_semana"] = pedidos["data"].dt.dayofweek.map(
    lambda numero: dias[numero]
)

# Cria a pasta para salvar os gráficos
os.makedirs("graficos", exist_ok=True)

# Define uma paleta de cores
azul = "#264653"
verde = "#2A9D8F"
laranja = "#E9C46A"


# GRÁFICO 1: HISTOGRAMA DO TEMPO DE ENTREGA


# Remove os valores nulos
tempos = pedidos["tempo_entrega_min"].dropna()

# Calcula os limites para identificar valores extremos usando o IQR
q1 = tempos.quantile(0.25)
q3 = tempos.quantile(0.75)
iqr = q3 - q1

limite_inferior = q1 - 1.5 * iqr
limite_superior = q3 + 1.5 * iqr

# Mantém somente os valores dentro dos limites
tempos_sem_extremos = tempos[
    (tempos >= limite_inferior) &
    (tempos <= limite_superior)
]

# Cria dois histogramas para comparação
fig, axs = plt.subplots(1, 2, figsize=(14, 5))

sns.histplot(tempos, bins=15, color=azul, ax=axs[0])
axs[0].set_title("Tempo de entrega com extremos")
axs[0].set_xlabel("Tempo de entrega (minutos)")
axs[0].set_ylabel("Quantidade de pedidos")

sns.histplot(tempos_sem_extremos, bins=15, color=verde, ax=axs[1])
axs[1].set_title("Tempo de entrega sem extremos")
axs[1].set_xlabel("Tempo de entrega (minutos)")
axs[1].set_ylabel("Quantidade de pedidos")

fig.suptitle("Distribuição do tempo de entrega", fontsize=16)
plt.tight_layout()
plt.savefig("graficos/histograma_tempo_entrega.png", dpi=150)


# O QUE VI:
# Foram encontrados 119 registros com tempo de entrega.
# O menor tempo foi de 13 minutos e o maior de 480 minutos.
# A média foi de aproximadamente 43,91 minutos, enquanto a mediana
# foi de 33 minutos. Após remover os valores extremos pelo IQR,
# restaram 116 registros.

# O QUE FARIA:
# Investigaria os três registros extremos para verificar se representam
# atrasos reais ou erros de preenchimento antes de decidir como tratá-los.


# GRÁFICO 2: BOXPLOT DA QUANTIDADE


plt.figure(figsize=(8, 5))

sns.boxplot(y=pedidos["qtd"], color=laranja)

plt.title("Distribuição da quantidade por pedido")
plt.xlabel("Pedidos")
plt.ylabel("Quantidade de itens")
plt.tight_layout()

plt.savefig("graficos/boxplot_quantidade.png", dpi=150)


# O QUE VI:
# A mediana da quantidade é 1 e 75% dos pedidos possuem até 2 unidades.
# Foram encontrados valores atípicos, incluindo uma quantidade mínima
# de -1 e uma máxima de 40 unidades.

# O QUE FARIA:
# Investigaria os pedidos com quantidades negativas e muito elevadas
# para identificar possíveis erros de registro ou situações especiais.


# GRÁFICO 3: PEDIDOS POR DIA DA SEMANA

ordem_dias = [
    "Segunda", "Terça", "Quarta", "Quinta",
    "Sexta", "Sábado", "Domingo"
]

plt.figure(figsize=(10, 5))

sns.countplot(
    data=pedidos,
    x="dia_semana",
    order=ordem_dias,
    color=verde
)

plt.title("Quantidade de pedidos por dia da semana")
plt.xlabel("Dia da semana")
plt.ylabel("Quantidade de pedidos")
plt.tight_layout()

plt.savefig("graficos/pedidos_por_dia.png", dpi=150)

plt.show()


# Mostra a quantidade de pedidos em cada dia
print("\n===== PEDIDOS POR DIA DA SEMANA =====")
print(pedidos["dia_semana"].value_counts().reindex(ordem_dias))


# O QUE VI:
# Domingo apresenta a maior quantidade de pedidos, com 153 registros,
# seguido por sábado, com 137, e sexta-feira, com 119.
# Terça e quinta apresentam o menor volume, com 66 pedidos cada.

# O QUE FARIA:
# Investigaria a possibilidade de reforçar a equipe e o estoque
# durante os finais de semana, principalmente aos domingos,
# considerando a maior demanda nesses dias.
