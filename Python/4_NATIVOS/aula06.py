import json

# Json: forma de se comunicar entre APIs/sistemas...
# Estruturação de dados

# dados = {
#     "nome": "Bonieky",
#     "idade": 90,
#     "cursos": ["PHP", "REACT", "PYTHON", "IA"]
# }

# Poderia ser .txt, mas .json é mais profissional
# with open("pessoa.json", "w") as file:
#     # Transformar o objeto em json de fato e escrever no arquivo
#     # Se não colocar ident, vai escrever tudo em uma linha só
#     json.dump(dados, file, indent=2, ensure_ascii=False)

# Vamos carregar um arquivo, transformar em json e ler o json
with open("pessoa.json", "r") as file:
    dados = json.load(file)

print(dados["nome"])
print(dados["cursos"])

for curso in dados["cursos"]:
    print(curso)

# json.dump() --> escrever
# json.load() --> ler

# Outro teste: não com objeto/json, e sim string
dados2 = '{ "nome": "Pedro", "idade": 50 }'
# json.loads() --> carregar de uma string
pessoa2 = json.loads(dados2)

print(pessoa2["nome"])