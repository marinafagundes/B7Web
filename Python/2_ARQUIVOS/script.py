# r = read
# w = write
# a = append
# x = create

archive = open("lista.txt", "r")
content = archive.read()

print(content)
# O cursor está no final do arquivo, então
# devemos fechar e reabrir o arquivo
archive.close()

archive = open("lista.txt", "r")
lines = archive.readlines()

for line in lines:
    print(f"Linha: {line.strip()}")
