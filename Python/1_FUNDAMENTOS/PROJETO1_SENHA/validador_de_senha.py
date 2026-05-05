password = input("Digite a sua senha: ")

if len(password) < 8:
    print("Senha inválida! Deve ter, no mínimo, 8 caracteres.")
elif password == "12345678":
    print("Senha inválida! Muito fácil")
else:
    print("Senha válida!")



# Gabarito

# password = input("Digite a sua senha: ")
# char_count = len(password)
# is_sequence = password == "12345678"
# if char_count < 8:
#     print("Senha inválida! Deve ter, no mínimo, 8 caracteres.")
# elif is_sequence == True:
#     print("Senha inválida! Muito fácil")
# else:
#     print("Senha válida!")

# Ou

# password = input("Digite a sua senha: ")
# if len(password) >= 8 and password != "12345678":
#     print("Senha válida!")
# else:
#     print("Senha inválida!")

# Ou

# password = input("Digite a sua senha: ")
# if len(password) >= 8 and password != "12345678":
#     print("Senha válida!")
# elif len(password) < 8:
#     print("Senha inválida! Deve ter, no mínimo, 8 caracteres.")
# elif password == "12345678":
#     print("Senha inválida! Muito fácil")