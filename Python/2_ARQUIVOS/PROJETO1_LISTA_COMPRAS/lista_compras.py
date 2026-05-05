# with open("compras.txt", "r") as archive:
#     for line in archive:
#         print(f"Item da lista: {line}")

# print("Exibiu todos os itens da lista!")
# opcao = input("Deseja adicionar mais itens na lista ([S] ou [N])? ")
# opcao = opcao.upper()
# if opcao == 'S':
#     with open("compras.txt", "a") as archive:
#         new_item = input("Digite o novo item: ")
#         new_item = new_item.title()
#         archive.write(f"{new_item}\n")
#     print("Item adicionado! Olhe como a lista de compras está agora:")
#     with open("compras.txt", "r") as archive:
#         for line in archive:
#             print(f"Item da lista: {line}")

# elif opcao == "N":
#     print("Finalizando o programa...")

# else:
#     print("Opção inválida!")
    
with open("compras.txt", "r") as archive:
    for line in archive:
        print(f"- {line.strip()}")

print("------------")

with open("compras.txt", "a") as archive:
    new_item = input("Digite o novo item: ")
    if new_item != "":
        archive.write(f"{new_item}\n")
        print("Item adicionado com sucesso!")
    else:
        print("Você não digitou nada...")