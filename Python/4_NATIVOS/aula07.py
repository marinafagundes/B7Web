# Código para algo agendado
import schedule
import time

# 1 - Função a ser executada
def dizer_oi():
    print("Opa, tudo bem?")

# 2 - Como repetir a execução da função (frequência)
# schedule.every(3).seconds.do(dizer_oi)

# A cada 1 h
# schedule.every(1).hour.do(dizer_oi)

# Em um horário específico do dia
schedule.every().day.at("16:34").do(dizer_oi)

# 3 - Garantir a execução e que o código vai continuar rodando
# e garantir que o schedule vai continuar sendo rodado
while True: # Loop infinito
    schedule.run_pending()
    time.sleep(1) # dá chance ao sistema de "relaxar" antes de rodar

