class colegio:
    def __init__(self,nombre,curso,edad,):
        self.nombre = nombre
        self.curso = curso
        self.edad = edad

    def estudiar(self):
        return f"{self.nombre} se puso a estudiar."
    
    def recreo(self):
        return f"{self.curso} salio a recreo"
    
    def sueldo(self):
        return f"el profesor {self.nombre} logro sacar su sueldo {self.monto:,}."   

class alumnos(colegio):
    def __init__(self, nombre, cargo, edad,notas):
        super().__init__(nombre, cargo, edad)
        self.notas = notas 


class profesores(colegio):
    def __init__(self, nombre, cargo, edad,sueldo):
        super().__init__(nombre, cargo, edad)
        self.monto = sueldo



vicente = alumnos("vicente","5-A",13,5.5)
gabriela = profesores("gabriela","3-B",35,15000000)


print(vicente.estudiar())
print(gabriela.sueldo())
print(vicente.recreo())