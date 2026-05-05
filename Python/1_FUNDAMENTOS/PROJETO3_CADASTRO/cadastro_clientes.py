class Person:
    def __init__(self, name, age):
        self._name = name
        self._age = int(age)

    def get_name(self):
        return self._name
    
    def get_age(self):
        return self._age
    
    def set_name(self, new_name):
        self._name = new_name

    def set_age(self, new_age):
        self._age = int(new_age)

class Client(Person):
    def __init__(self, name, age, email, ltv):
        super().__init__(name, age)
        self._email = email
        self._ltv = float(ltv)

    def get_email(self):
        return self._email
    
    def get_ltv(self):
        return self._ltv
    
    def set_email(self, new_email):
        self._email = new_email

    def set_ltv(self, new_ltv):
        self._ltv = float(new_ltv) 

    def print_client(self):
        print(f"{self._name} tem {self._age}. Seu e-mail é {self._email}. Seu LTV é: R${float(self._ltv)}")

client1 = Client("Ana", 25, "ana@email.com", 1500)
client2 = Client("José", 52, "jose@email.com", 5000)

clients = []
clients.append(client1)
clients.append(client2)

sum = 0

for client in clients:
    client.print_client()
    sum = sum + client.get_ltv()
    
print(f"A soma do LTV (Lifetime Value) de todos os clientes é: R$ {float(sum)}")