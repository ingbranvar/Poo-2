class Persona:
    def __init__(self,nombre,apellido):
        self.nombre=nombre
        self.apellido=apellido
        
    def mostrar_persona(self):
        print(f''' Persona:
        Nombre: {self.nombre}
        Apellido:{self.apellido}''')
        print(f'Dir mem persona1: {id(self)}')
        print(f'Dir mem persona1: {hex(id(self))}')
        
if __name__ == '__main__':
    #Creacion de un primer objeto
    Persona1=Persona('Brandon','Vargas')#Asi se crea un objeto vacio en la memoria
    Persona1.mostrar_persona()
    print(f'Dir mem persona1: {id(Persona1)}')
    print(f'Dir mem persona1: {hex(id(Persona1))}')