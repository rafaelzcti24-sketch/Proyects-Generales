from persona import Persona

class Empleado(Persona):
    def __Init__ (self, nombre, edad, puesto, salario):
        super.__init__(nombre, edad)
        self.puesto= puesto
        self.salario=salario

    def mostrar_detalles(self):
        return f""" Nombre del empleado: {self.nombre}
                    Edad:{self.Edad}
                    Puesto: {self.puesto}
                    Salario: {self.salario} """
                    