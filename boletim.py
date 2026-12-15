import csv

# 1. Abrindo o arquivo de notas
with open("notas.csv", "r", encoding="utf-8") as arquivo:
    leitor = csv.DictReader(arquivo)

    resultados = []

    # 2. Percorrendo os alunos
    for aluno in leitor:

        # 3. Convertendo as notas para números
        nota1 = float(aluno["nota1"])
        nota2 = float(aluno["nota2"])

        # 4. Calculando a média
        media = (nota1 + nota2) / 2

        # 5. Classificando o aluno
        if media >= 7:
            situacao = "Aprovado"
        else:
            situacao = "Reprovado"

        # 6. Guardando os resultados
        resultados.append({
            "nome": aluno["nome"],
            "media": round(media, 2),
            "situacao": situacao
        })


# 7. Criando o arquivo de resultado
with open("resultado.csv", "w", newline="", encoding="utf-8") as arquivo:
    campos = ["nome", "media", "situacao"]

    escritor = csv.DictWriter(arquivo, fieldnames=campos)

    escritor.writeheader()

    escritor.writerows(resultados)


print("Boletim gerado com sucesso!")
