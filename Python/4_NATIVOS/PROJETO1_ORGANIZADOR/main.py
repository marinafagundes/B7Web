# Primeiro passo: criar ambiente virtual 
# no terminal

# python3 -m venv venv
# source venv/bin/activate

# Projeto: ler a pasta downloads
# e categorizar os arquivos em novas pastas

# Segundo passo: quais são as pastas
# a serem criadas? 

# Lista de pastas e tipos
# de arquivo para cada uma

# Terceiro passo: vasculhar arquivos
# e movê-los para as pastas de interesse

import os

# Pasta principal
folder = "downloads"

# Objeto com novas pastas e tipo de arquivos
file_types = {
    "images": [".jpg", ".png", ".gif"],
    "docs": [".txt", ".doc", ".pdf", ".csv"],
    "videos": [".mp4", ".mov"],
    "softwares": [".zip", ".exe", ".pkg", ".dmg"],
    "others": []
}

# Com base no nome do arquivo, definir
# a pasta para qual ele irá
def folder_to_move(file):
    # [1] garante que vai pegar só a extensão, e não nome + extensão 
    ext = os.path.splitext(file)[1]

    # Verificar se a extensão "bate" com as listadas para a pasta
    for folder_name in file_types:
        for allowed_extension in file_types[folder_name]:
            if allowed_extension == ext:
                return folder_name

    return "others"

# É possível percorrer o objeto com "for"
for folder_name in file_types:
    # path.join() deixa o comando compatível com diferentes SOs
    # se a pasta não existir, será criada
    if os.path.exists(os.path.join(folder, folder_name)) == False:
        os.mkdir(os.path.join(folder, folder_name))

# Listar conteúdo da pasta de interess

list = os.listdir(folder)

for file in list:
    # Caminho de origem
    origin_path = os.path.join(folder, file)

    # Verificar se é arquivo ou pasta
    # Se for pasta, ignora
    # Lembrar que downloads não é onde o código está
    if os.path.isfile(origin_path):
        # Define para onde o arquivo será enviado
        # Baseado em sua extensão
        destiny_folder = folder_to_move(file)
        destiny_path = os.path.join(folder, destiny_folder, file)
        os.rename(origin_path, destiny_path)
