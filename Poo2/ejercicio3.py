class CuentaBancaria:
    def __init__(self,titular,saldo):
        titular=titular
        saldo=0
    
    def depositar(self,monto):
        if monto>0:
            self.saldo += monto
        
        
    def retirar(self,monto):
        if self.saldo<=0:
            self.saldo -=monto
        
    def mostrar_saldo(self):
        print(f'Saldo: {self.saldo}')
        
    if __name__ == '__main__':
    #Creacion de un primer objeto
    titular1=titular1('Brandon Vargas',saldo)#Asi se crea un objeto vacio en la memoria
    Persona1.mostrar_persona()