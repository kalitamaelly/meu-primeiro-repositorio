
import pandas as pd

# 1. Leitura dos arquivos CSV
pedidos = pd.read_csv("pedidos.csv")
produtos = pd.read_csv("produtos.csv")

# 2. Junção dos dados
base = pedidos.merge(
    produtos,
    on="id_produto",
    how="left",
    validate="m:1"
)

# 3. Visão geral da tabela
print("\n===== FORMATO DA TABELA (SHAPE) =====")
print(base.shape)

print("\n===== PRIMEIRAS LINHAS (HEAD) =====")
print(base.head())

print("\n===== INFORMAÇÕES DAS COLUNAS (INFO) =====")
base.info()

print("\n===== ESTATÍSTICAS DESCRITIVAS (DESCRIBE) =====")
print(base.describe())

# 4. Proporção de valores nulos por coluna
print("\n===== PROPORÇÃO DE VALORES NULOS =====")
proporcao_nulos = base.isnull().mean().sort_values(ascending=False)
print(proporcao_nulos)

# 5. Número de linhas duplicadas
print("\n===== NÚMERO DE DUPLICADOS =====")
duplicados = base.duplicated().sum()
print(duplicados)

# 6. Valores distintos da coluna canal
print("\n===== CANAIS DE VENDA =====")
canais = base["canal"].unique()
print(canais)

# 7. Observações da análise
# OBSERVAÇÃO 1: Verifique quantas linhas e colunas a tabela possui.
# OBSERVAÇÃO 2: Identifique quais colunas possuem valores nulos e em qual proporção.
# OBSERVAÇÃO 3: Observe os canais de venda disponíveis e verifique se existem duplicados.
