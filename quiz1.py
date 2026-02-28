class Nodo:
    def __init__(self, cedula, nombre, habitacion):
        self.cedula = cedula
        self.nombre = nombre
        self.habitacion = habitacion
        self.siguiente = None

class hotel:
    def __init__(self):
        self.ent = None
        self.sal = None
        self.habitaciones = [False]*51
    
    def menu(self):
        while True:
            print("1. Registrar entrada")
            print("2. Registrar salida")
            print("3. Consulta por cedula")
            print("4. Consulta total por orden de llegada")
            print("5. Habitaciones disponibles")
            print("6. Habitaciones ocupadas")
            print("7. Ver historial de salidas")
            print("0. Cerrar menu")
            opcion = input("Escoja su opcion de registro: ")
            if opcion=="1": 
                self.entrada()
            elif opcion=="2":
                self.salida()
            elif opcion=="3":
                self.por_cedula()
            elif opcion=="4":
                self.todos()
            elif opcion=="5":
                self.disp()
            elif opcion=="6":
                self.ocup()
            elif opcion=="7":
                self.hist()
            elif opcion=="0":
                break
    
    def entrada(self):
        print("")
        print("registro de entrada")
        print("")
        CC = int(input("cedula: "))
        nom = input("nombre: ")
        print("Habitaciones disponibles:")
        disponibles = []

        for i in range(1, 51):
            if not self.habitaciones[i]:
                disponibles.append(i)

        print(disponibles)
        hab = int(input("habitacion: "))
        
        while hab < 1 or hab > 50:
            print("Error: Numero de habitacion invalido (debe ser entre 1 y 50)")
            hab = int(input("habitacion: "))        
        while self.habitaciones[hab]:
            print("Error: Esa habitacion ya esta ocupada")
            hab = int(input("Elija otra habitacion: "))
        
        nodo = Nodo(CC, nom, hab)
        nodo.siguiente = self.ent
        self.ent = nodo
        self.habitaciones[hab] = True
        print("")
        print("Registro realizado")
        print("")
    
    def salida(self):
        print("")
        print("registro salida")
        print("")        
        if self.ent is None:
            print("No hay huespedes en el hotel")
            return
        CC = int(input("cedula: "))        
        ant = None
        act = self.ent
        encontrado = False

        while act is not None:
            if act.cedula == CC:
                encontrado = True
                break
            ant = act
            act = act.siguiente
        
        if not encontrado:
            print("No hay huspedes registrados con ese documento")
            return     
           
        print("Nombre:", {act.nombre}, "Habitacion:", {act.habitacion})
        sale = Nodo(act.cedula, act.nombre, act.habitacion)
        sale.siguiente = self.sal
        self.sal = sale
        self.habitaciones[act.habitacion] = False
        if ant is None:
            self.ent = act.siguiente
        else:
            ant.siguiente = act.siguiente
        
        print("Salida registrada correctamente")
    
    def todos(self):
        lista = []
        act = self.ent
        while act:
            lista.append(act)
            act = act.siguiente
        for i, hab in enumerate(reversed(lista)):
            print(i+1, hab.nombre, hab.cedula, "habitacion:", hab.habitacion)

    def por_cedula(self):
        print("consulta por cedula")
        CC = int(input("cedula: "))        
        act = self.ent
        encontrado = False

        while act is not None:
            if act.cedula == CC:
                print("Documento de identidad:", act.cedula)
                print("Nombre:", act.nombre)
                print("Habitacion:", act.habitacion)
                encontrado = True
                break
            act = act.siguiente
        
        if not encontrado:
            print("No hay ningun huesped con esa cedula")
        
    def disp(self):
        print("")
        print("las habitaciones disponibles son:")
        print("")
        print([i for i in range(1,51) if not self.habitaciones[i]])
    
    def ocup(self):
        act = self.ent
        while act:
            print("habitacion ",{act.habitacion},":", {act.nombre})
            act = act.siguiente
    
    def hist(self):
        act = self.sal
        while act:
            print({act.nombre}, "habitacion: ",{act.habitacion})
            act = act.siguiente

if __name__ == "__main__":
    hotel().menu()
