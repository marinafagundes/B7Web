import datetime

# Comparando datas
data = datetime.datetime.strptime("10/03/1995", "%d/%m/%Y")
data2 = datetime.datetime.strptime("15/03/1995", "%d/%m/%Y")

# tres_dias = data + datetime.timedelta(days = 3)
# print(tres_dias)

data_delta = data2 - data
print(data_delta.days)
print(f"Entre o dia {data.strftime("%d/%m")} e o dia {data2.strftime("%d/%m")} se passaram {data_delta.days} dias")