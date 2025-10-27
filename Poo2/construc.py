class Persona:
    def __init__(self,nombre,apellido):
        self.nombre=nombre
        self.apellido=apellido
        
    def mostrar_persona(self):
        print(f''' Persona:
            Nombre: {self.nombre}
            Apellido:{self.apellido}''')
        
if __name__ == '__main__':
    #Creacion de un primer objeto
    Persona1=Persona('Brandon','Vargas')#Asi se crea un objeto vacio en la memoria
    Persona1.mostrar_persona()