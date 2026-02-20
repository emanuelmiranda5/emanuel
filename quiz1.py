class huesped:
    def __init__(self, cedula, nombre, Numerohabitacion):
        self.cedula = cedula
        self.nombre = nombre
        self.Numerohabitacion = Numerohabitacion

class habitacion:
    def __init__(self, numero):
        self.numero = numero
        self.disponible = True

class hotel:
    def __init__(self, total_habitaciones):
        self.cabeza = None
        self.habitaciones = [habitacion(i) for i in range(1, total_habitaciones + 1)]

    def registrar(self, cedula, nombre, num_habitacion):

        hab = self.habitaciones[num_habitacion - 1]

        if not hab.disponible:
            print("Habitación ocupada")
            return

        nuevo = huesped(cedula, nombre, num_habitacion)

        if self.cabeza is None:
            self.cabeza = nuevo
        else:
            actual = self.cabeza
            while actual.siguiente:
                actual = actual.siguiente
            actual.siguiente = nuevo

        hab.disponible = False