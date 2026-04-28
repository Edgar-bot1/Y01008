class Cliente:
    def __init__(self, nombre, edad, saldo):
        self.nombre = nombre
        self.edad = edad
        self.saldo = saldo

    def get_nombre(self):
        return self.nombre

    def get_edad(self):
        return self.edad

    def get_saldo(self):
        return self.saldo