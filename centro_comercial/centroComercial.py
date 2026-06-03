"""
Voy a hacer un gestor de locales para un centro comercial
El centro comercial tiene 1500 metros cuadrados de los cuales 200 metros cuadrados se 
reservan a zonas comunes. 
El centro comercial tiene dos plantas. 
La de arriba, más barata, cuenta con 
700 metros cuadrados divididos en 8 locales con las siguientes dimensiones y alquileres:
-Local_1_1: 70 metros cuadrados - alquiler: 900 euros mes
-local_2_1: 70 metros cuadrados - alquiler: 900 euros mes
-Local_3_1: 70 metros cuadrados -alquiler: 900 euros al mes
-Local_4_1: 70 metros cuadrados -alquiler: 900 euros al mes
-Local_5_1: 100 metros cuadrados - alquiler: 1200 euros al mes
-Local_6_1: 100 metros cuadrados - alquiler: 1200 euros al mes 
-Local_7_1: 110 metros cuadrados - alquiler: 1500 euros al mes
-local_8_1: 110 metros cuadrados -alquiler: 1500 euros al mes
La de abajo, es más cara porque está a pie de calle y tiene 600 cuadrados
divididos en varios locales con las siguientes dimensiones y alquileres:
-Local_1_2: 100 metros cuadrados - alquiler 2000 euros al mes
-Local_2_2: 100 metros cuadrados - alquiler 2000 euros al mes
- Local_3_2: 100 metros cuadrados -alquiler 2000 euros al mes
-local_4_2: 100 metros cuadrados - alquiler: 2000 euros al mes
-Local_5_2: 200 metros cuadrados - alquiler: 4000 euros al mes
Se necesita saber:
Cuantos locales están alquilados en este momento
Cuantos locales están libres en este momento
Cuanto dinero se ingresa al mes por lo locales alquilados
"""
class Local:
    def __init__(self, nombre: str, planta: str, metros_cuadrados: int, alquiler:int):
        self.nombre = nombre
        self.planta = planta  
        self.metros_cuadrados = metros_cuadrados
        self.alquiler = alquiler
        self.alquilado = False

    def __str__(self):
        #Mirar a ver si el local está alquilado o no 
        estado = "Alquilado" if self.alquilado else "Libre"
        return f"{self.nombre} - {self.metros_cuadrados} m² - {self.alquiler} euros/mes - [{estado}]"
    
class CentroComercial:
    def __init__(self):
        self.locales = {}
        self.cargar_locales_iniciales()

    def cargar_locales_iniciales(self):
        #Locales de la planta de arriba
        locales_alta = [
            ("Local_1_1", 70, 900), ("Local_2_1", 70, 900), 
            ("Local_3_1", 70, 900), ("Local_4_1", 70, 900),
            ("Local_5_1", 100, 1200), ("Local_6_1", 100, 1200),
            ("Local_7_1", 110, 1500), ("Local_8_1", 110, 1500)
        ]
        for nombre, metros_cuadrados, alquiler in locales_alta:
            self.locales[nombre.lower()] = Local(nombre, "Planta alta", metros_cuadrados, alquiler) 
        #Locales de la planta de abajo
        locales_baja = [
            ("Local_1_2", 100, 2000),
            ("Local_2_2", 100, 2000),
            ("Local_3_2", 100, 2000),
            ("Local_4_2", 100, 2000),
            ("Local_5_2", 200, 4000)
            ]
        for nombre, metros_cuadrados, alquiler in locales_baja:
            self.locales[nombre.lower()] = Local(nombre, "Planta baja", metros_cuadrados, alquiler)
            
    def mostrar_estado_general_centro_comercial(self):
        print("estado general del centro comercial:")
        locales_alquilados = [l for l in self.locales.values() if l.alquilado]
        locales_libres = [l for l in self.locales.values() if not l.alquilado]

        print(f"Locales alquilados: {len(locales_alquilados)}")
        print(f"Locales libres: {len(locales_libres)}")

        porcentaje = self.calcular_porcentaje_ocupacion() 
        print(f"Porcentaje de Ocupación: {porcentaje:.2f}%")

        ingresos_mensuales = sum(l.alquiler for l in locales_alquilados)
        print(f"Los ingresos mensuales por los locales alquilados es de: {ingresos_mensuales}")

    def listar_locales(self):
        print("Listado de locales del centro comercial:")
        for local in self.locales.values():
            print(local)

    def cambiar_estado_local(self, nombre_local, alquilar=True):
        nombre_buscar = nombre_local.lower()
        if nombre_buscar in self.locales:
            local = self.locales[nombre_buscar]
            if alquilar:
                if local.alquilado:
                    print(f"El {local.nombre} ya estaba alquilado")
                else:
                    local.alquilado = True
                print(f"{local.nombre} alquilado con éxito")
            else:
                if not local.alquilado:
                    print(f"El {local.nombre} ya estaba libre.")
                else:
                    local.alquilado = False
                    print(f"¡{local.nombre} ahora está libre!")
        else:
            print("Error: El local introducido no existe.")

    def calcular_porcentaje_ocupacion(self):
        if not self.locales:
            return 0.0
        
        locales_alquilados = sum(1 for l in self.locales.values() if l.alquilado)
        total_locales = len(self.locales)
        
        # Calcular porcentaje
        return (locales_alquilados / total_locales) * 100

def menu():
    cc = CentroComercial()

    while True:
        print("\nGestor de Centro Comercial. Seleccione lo que le interese")
        print("1._ Ver resumen de ocupación e ingresos")
        print("2._ Ver listado completo de locales")
        print("3._ Alquilar un local")
        print("4-_ Dejar un local")
        print("5._ Salir")

        opcion = input("Selecciona una opción del 1 al 4 y 5 para salir: ")

        if opcion == "1":
            # Asegúrate de que este método se llama así exactamente en tu clase CentroComercial
            cc.mostrar_estado_general_centro_comercial() 
        elif opcion == "2":
            cc.listar_locales()
        elif opcion == "3":
            nombre = input("Introduce el nombre del local que quieras alquilar, por ejemplo: Local_1_1: ")
            cc.cambiar_estado_local(nombre, alquilar=True)
        elif opcion == "4":
            nombre = input("Introduce el nombre del local del que quieres rescindir el contrato, por ejemplo: Local_1_1: ")
            cc.cambiar_estado_local(nombre, alquilar=False)
        elif opcion == "5":
            print("Saliendo del gestor. Muchas gracias por usar nuestro servicio")
            break  # <-- Ahora SÍ está dentro de la opción 5 (con su tabulación correcta)
        else: 
            print("Opción no válida. Inténtalo de nuevo.")


# Ejecutar el programa
if __name__ == "__main__":
    menu()