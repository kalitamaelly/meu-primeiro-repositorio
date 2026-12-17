
import numpy as np

# 1. Criar uma matriz 3x4 com valores de 1 a 12
matriz = np.arange(1, 13).reshape(3, 4)

# 2. Mostrar informações da matriz
print("Matriz:")
print(matriz)

print("\nFormato da matriz (shape):")
print(matriz.shape)

print("\nNúmero de dimensões (ndim):")
print(matriz.ndim)

print("\nQuantidade de elementos (size):")
print(matriz.size)

# 3. Selecionar a segunda linha
print("\nSegunda linha:")
print(matriz[1, :])

# 4. Selecionar a última coluna
print("\nÚltima coluna:")
print(matriz[:, -1])

# 5. Selecionar o bloco central
print("\nBloco central:")
print(matriz[0:2, 1:3])

# 6. Criar uma máscara para selecionar valores pares
mascara = matriz % 2 == 0

print("\nMáscara dos valores pares:")
print(mascara)

# 7. Listar os valores pares e contar quantos são
pares = matriz[mascara]

print("\nValores pares:")
print(pares)

print("\nQuantidade de valores pares:")
print(len(pares))
