
import numpy as np

# 1. Criar a matriz de notas 4x3
notas = np.array([
    [8.5, 7.0, 9.0],
    [6.0, 5.5, 7.0],
    [9.5, 9.0, 8.5],
    [5.0, 6.5, 6.0]
])

print("Matriz original:")
print(notas)

# 2. Normalização Min-Max por coluna
minimos = notas.min(axis=0)
maximos = notas.max(axis=0)

normalizacao_minmax = (notas - minimos) / (maximos - minimos)

print("\nNormalização Min-Max:")
print(np.round(normalizacao_minmax, 2))

# 3. Normalização Z-score por coluna
medias = notas.mean(axis=0)
desvios = notas.std(axis=0)

normalizacao_zscore = (notas - medias) / desvios

print("\nNormalização Z-score:")
print(np.round(normalizacao_zscore, 2))

# 4. Conferir médias e desvios padrão do Z-score
print("\nMédias das colunas normalizadas:")
print(np.round(normalizacao_zscore.mean(axis=0), 2))

print("\nDesvios padrão das colunas normalizadas:")
print(np.round(normalizacao_zscore.std(axis=0), 2))
