class Hospital:
    total_hospitales = 0

    def __init__(self, nombre, direccion, especialidad):
        self.nombre = nombre
        self.direccion = direccion
        self.especialidad = especialidad
        Hospital.total_hospitales += 1

    def dar_alta(self):
        print(f"Alta del paciente en el hospital {self.nombre}")

    def ingresar_paciente(self, paciente):
        print(f"Se ha ingresado un paciente en el hospital {self.nombre}, llamado {paciente.nombre}")


class Paciente:
    def __init__(self, nombre, edad, condicion_clinica):
        # Propiedades publicas
        self.nombre = nombre
        self.edad = edad
        self.condicion_clinica = condicion_clinica

        # Propiedades protegidas
        self._examen_sangre = False # No se ha hecho ningun examen, variable protegida

    @property
    def examen_sangre(self):
        return self._examen_sangre

    @examen_sangre.setter
    def examen_sangre(self, valor_examen):
        if(type(valor_examen) != bool):
            raise ValueError("El tipo permitido para cambiar este valor es un booleano: True/False")
        self._examen_sangre = valor_examen


paciente1 = Paciente("Juan Perez", 28, "Pulmonia")
print(paciente1._examen_sangre)
paciente1.examen_sangre = True

print(paciente1._examen_sangre)


hospital = Hospital("Dario Contreras", "Santo Domingo Este", "Traumas fisicos")
print("Tenemos un total de ", Hospital.total_hospitales, "Hospitales")

hospital.ingresar_paciente(paciente1)

# hospita2 = Hospital("Hospiten", "Distrito Nacional", "Cuidado general")
# print("Tenemos un total de ", Hospital.total_hospitales, "Hospitales")


