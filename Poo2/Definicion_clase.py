class Persona:
    #agregar el metodo de inicializar atributos
    def inicializar_persona(self, nombre, apellido):
        #Creamos atributos a la clase
        self.nombre=nombre
        self.apellido=apellido
        
    def mostrar_persona(self):
        print(f''' Persona:
            Nombre: {self.nombre}
            Apellido:{self.apellido}''')
        
if __name__ == '__main__':
    
    Persona1=Persona()
    Persona1.inicializar_persona('Oscar','Rodriguez')
    Persona1.mostrar_persona()