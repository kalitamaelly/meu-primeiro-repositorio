
import json

# 1. Criando uma lista de contatos
contatos = [
    {
        "nome": "Ana Silva",
        "telefone": "48999991234",
        "cidade": "Florianópolis"
    },
    {
        "nome": "João Souza",
        "telefone": "48988885678",
        "cidade": "São José"
    },
    {
        "nome": "Maria Oliveira",
        "telefone": "48977770000",
        "cidade": "Florianópolis"
    },
    {
        "nome": "Pedro Santos",
        "telefone": "48966661234",
        "cidade": "Palhoça"
    }
]

# 2. Gravando os contatos no arquivo JSON
with open("contatos.json", "w", encoding="utf-8") as arquivo:
    json.dump(contatos, arquivo, indent=2, ensure_ascii=False)


# 3. Lendo os contatos do arquivo JSON
with open("contatos.json", "r", encoding="utf-8") as arquivo:
    contatos_lidos = json.load(arquivo)


# 4. Escolhendo a cidade
cidade_escolhida = "Florianópolis"

# 5. Filtrando os contatos
print(f"Contatos de {cidade_escolhida}:")

for contato in contatos_lidos:
    if contato["cidade"] == cidade_escolhida:
        print(contato["nome"], "-", contato["telefone"])
