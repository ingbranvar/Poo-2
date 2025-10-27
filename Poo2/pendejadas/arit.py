import math

class Aritmetica: 

    def __init__(self, operando1, operando2): 

        self.operando1 = operando1 

        self.operando2 = operando2 

 

    def sumar(self): 

        resultado = self.operando1 + self.operando2 

        print(f'Resultado suma: {resultado}') 

 

    def restar(self): 

        resultado = self.operando1 - self.operando2 

        print(f'Resultado resta: {resultado}') 

 

    def multiplicar(self): 

        resultado = self.operando1 * self.operando2 

        print(f'Resultado multiplicación: {resultado}') 

 

    def dividir(self): 

        resultado = self.operando1 / self.operando2 

        print(f'Resultado división: {resultado}') 

    def exponencial(self):
        resultado = self.operando1 ** self.operando2
        print(f'Resultado exponencial: {resultado}')

    def logaritmico(self):
        resultado= math.log(self.operando1)
        resultado2= math.log(self.operando1,self.operando2)

        print(f'Resultado Logaritmico: {resultado}')
        print(f'Resultado Logaritmico2 {resultado2}')

 

 

# Programa principal 

if __name__ == '__main__': 

    print('*** Ejemplo Clase Artimética ***') 

    aritmetica1 = Aritmetica(5, 7) 

    aritmetica1.sumar() 

    aritmetica1.restar() 

    # Segundo objeto 

    aritmetica2 = Aritmetica(4, 4) 

    print() 

    aritmetica2.sumar() 

    aritmetica2.multiplicar() 

    aritmetica2.exponencial()

    aritmetica2.logaritmico()

    