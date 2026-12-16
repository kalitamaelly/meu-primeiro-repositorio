
import csv
import json

# 1. Escolhendo o arquivo CSV
arquivo_csv = input("Digite o nome do arquivo CSV: ")

# 2. Criando uma lista para armazenar os dados
dados = []

# 3. Abrindo e lendo o CSV
with open(arquivo_csv, "r", encoding="utf-8") as arquivo:
    leitor = csv.DictReader(arquivo)

    # 4. Percorrendo as linhas do arquivo
    for linha in leitor:

        # 5. Convertendo as notas para números
        linha["nota1"] = float(linha["nota1"])
        linha["nota2"] = float(linha["nota2"])

        # 6. Adicionando os dados à lista
        dados.append(linha)


# 7. Gravando os dados no arquivo JSON
with open("dados.json", "w", encoding="utf-8") as arquivo:
    json.dump(dados, arquivo, indent=2, ensure_ascii=False)


print("Conversão realizada com sucesso!")
print("Arquivo dados.json criado!")
