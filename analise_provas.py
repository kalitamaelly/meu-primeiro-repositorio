
import pandas as pd
import numpy as np

# 1. Ler o arquivo CSV
df = pd.read_csv("provas.csv")

# 2. Extrair as notas e transformar em matriz NumPy
notas = df[["prova1", "prova2", "prova3"]].to_numpy()

# 3. Definir os pesos das provas
pesos = np.array([0.3, 0.3, 0.4])

# 4. Calcular a média ponderada
media_ponderada = np.sum(notas * pesos, axis=1)

# 5. Classificar os alunos
classificacao = np.where(
    media_ponderada >= 7,
    "Aprovado",
    "Reprovado"
)

# 6. Calcular o Z-score por coluna
medias = notas.mean(axis=0)
desvios = notas.std(axis=0)

notas_zscore = (notas - medias) / desvios

# 7. Adicionar os resultados ao DataFrame
df["media_ponderada"] = np.round(media_ponderada, 2)
df["classificacao"] = classificacao

df["prova1_zscore"] = np.round(notas_zscore[:, 0], 2)
df["prova2_zscore"] = np.round(notas_zscore[:, 1], 2)
df["prova3_zscore"] = np.round(notas_zscore[:, 2], 2)

# 8. Salvar o resultado completo
df.to_csv("resultado_provas.csv", index=False)

# 9. Mostrar os resultados
print("Resultado completo:")
print(df)

print("\nMédias ponderadas:")
print(media_ponderada)

print("\nClassificação:")
print(classificacao)

print("\nMédias das provas após Z-score:")
print(notas_zscore.mean(axis=0))

print("\nDesvios padrão após Z-score:")
print(notas_zscore.std(axis=0))

print("\nArquivo resultado_provas.csv criado com sucesso!")
