# Se o arquivo não existir, ele é criado
# com write, o conteúdo existente é ignorado e sobrescrito

archive = open("lista.txt", "w")

# archive.write("teste\n")
# archive.write("teste2\n")
# archive.close()
list = ["Bonieky\n", "Pedro\n", "João\n"]
archive.writelines(list)
archive.close()

# adiciona ao final: "a"
archive = open("lista.txt", "a")
archive.write("Ana\n")
archive.write("Maria\n")
archive.close()