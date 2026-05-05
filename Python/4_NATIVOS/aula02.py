import datetime

agora = datetime.datetime.now()
print(agora)
print(agora.year)
print(agora.month)
print(agora.day)

data = f"{agora.day}/{agora.month}/{agora.year}"
print(data)

# Formatação oficial de data
# Cuidado para não colocar / se for usar esse
# formato para nomear arquivos
data_oficial = agora.strftime("%d/%m/%Y %H:%M:%S")
print(data_oficial)

data_eua = agora.strftime("%m/%d/%Y %H:%M:%S")
print(data_eua)

data_int = agora.strftime("%Y-%m-%d %H:%M:%S")
print(data_int)

# Definir data específica

data_def = datetime.date(2020, 1, 1)
print(data_def.strftime("%d/%m/%Y %H:%M:%S"))

data_def_h = datetime.datetime(2020, 1, 1, 18, 30, 10)
print(data_def_h.strftime("%d/%m/%Y %H:%M:%S"))

data_def_2 = datetime.datetime.strptime("12/03/1995", "%d/%m/%Y")
print(data_def_2.year)