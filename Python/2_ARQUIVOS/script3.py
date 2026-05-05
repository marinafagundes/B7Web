# ler o arquivo
with open("lista.txt", "r") as archive:
        for line in archive:
             print(line.strip())   

# sobrescrever
with open("lista.txt", "w") as archive:
        archive.write("teste\n")
        archive.write("teste2\n")  
print("Finalizada as alterações no arquivo!")