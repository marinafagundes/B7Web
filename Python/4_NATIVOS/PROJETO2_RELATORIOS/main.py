import os
import datetime

if os.path.exists("reports") == False:
    os.mkdir("reports")
    
now_date = datetime.datetime.now()
# file_name = f"{now_date.strftime("%Y-%m-%d_%H-%M-%S")}.txt"
# file_name = f"{now_date.strftime("%Y%m%d_%H%M%S")}.txt"
# Se quiser que relatórios escritos no mesmo minuto fiquem no mesmo arquivo
file_name = f"{now_date.strftime("%Y%m%d_%H%M")}.txt"
report_path = os.path.join("reports", file_name)

report_content = f"Relatório feito em {now_date.strftime("%d/%m/%Y %H:%M:%S")}\n"

# 
with open(report_path, "a") as file:
    file.write(report_content)

print("Relatório gerado com sucesso!")