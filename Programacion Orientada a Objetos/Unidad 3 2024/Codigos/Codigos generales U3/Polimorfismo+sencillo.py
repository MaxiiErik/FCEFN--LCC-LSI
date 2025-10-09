class Estudiante:
    def describir(self):
        print("Soy un estudiante")
        
class Docente:
    def describir(self):
        print("Soy un Docente")

class Trabajador:
    def describir(self):
        print("Soy un trabajador")


def describirP(persona):
    persona.describir()


persona=Estudiante()
describirP(persona)