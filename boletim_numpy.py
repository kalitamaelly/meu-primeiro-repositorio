
import numpy as np

# 1. Criar a matriz de notas
notas = np.array([
    [8.5, 7.0, 9.0],
    [6.0, 5.5, 7.0],
    [9.5, 9.0, 8.5],
    [5.0, 6.5, 6.0]
])

# 2. Calcular a média de cada aluno
media_alunos = np.mean(notas, axis=1)
media_alunos = np.round(media_alunos, 2)

# 3. Calcular a média de cada prova
media_provas = np.mean(notas, axis=0)
media_provas = np.round(media_provas, 2)

# 4. Classificar os alunos
classificacao = np.where(
    media_alunos >= 7,
    "Aprovado",
    "Reprovado"
)

# 5. Encontrar o aluno com a maior média
indice_maior_media = np.argmax(media_alunos)

# 6. Mostrar os resultados
print("Matriz de notas:")
print(notas)

print("\nMédia de cada aluno:")
print(media_alunos)

print("\nMédia de cada prova:")
print(media_provas)

print("\nClassificação dos alunos:")
print(classificacao)

print("\nAluno com a maior média:")
print(f"Aluno {indice_maior_media + 1}")

print(f"Maior média: {media_alunos[indice_maior_media]}")
