import os

folder = "downloads"
file_types = {
    "images": [".jpg", ".png", ".gif"],
    "docs": [".txt", ".csv", ".doc", ".pdf"],
    "videos": [".mp4", ".mov"],
    "software": [".zip", ".exe", ".dmg", ".pkg"],
    "others": []
}

def folder_to_move(file):
    ext = os.path.splitext(file)[1]
    for folder_name in file_types:
        for allowed_extension in file_types[folder_name]:
            if allowed_extension == ext:
                return folder_name
    return "others"

for folder_name in file_types:
    if os.path.exists(os.path.join(folder, folder_name)) == False:
        os.mkdir(os.path.join(folder, folder_name))

list = os.listdir(folder)
for file in list:
    origin_path = os.path.join(folder, file)
    if os.path.isfile(origin_path):
        destiny_folder = folder_to_move(file)
        destiny_path = os.path.join(folder, destiny_folder, file)
        os.rename(origin_path, destiny_path)