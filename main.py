# (POO)

class ClimaSemanal:
    """
    Clase que representa y gestiona los datos del clima de una semana.
    Aplica encapsulamiento al mantener los datos dentro del objeto.
    """
    def __init__(self):
        # Atributo: Aquí se encapsulan los datos (temperaturas)
        self.__temperaturas = [] 

    def ingresar_datos(self):
        """
        Método para solicitar las temperaturas diarias y almacenarlas en el atributo.
        """
        print("\n--- Modo: Programación Orientada a Objetos (POO) ---")
        dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
        
        for i, dia in enumerate(dias):
            while True:
                try:
                    # 'self.temperaturas' guarda el dato DENTRO del objeto
                    temp = float(input(f"Ingrese la temperatura del {dia}: "))
                    self.__temperaturas.append(temp)
                    break
                except ValueError:
                    print("Error: Por favor, ingrese un valor numérico para la temperatura.")
    
    def calcular_promedio(self):
        """
        Método para calcular el promedio semanal utilizando los datos encapsulados.
        """
        if not self.__temperaturas:
            return 0
        
        suma_total = sum(self.__temperaturas)
        cantidad_dias = len(self.__temperaturas)
        
        promedio = suma_total / cantidad_dias
        return promedio

# Crear un objeto (instancia) de la clase
datos_clima = ClimaSemanal()

# Llamar a los métodos del objeto para ingresar y procesar
datos_clima.ingresar_datos()
promedio_final_poo = datos_clima.calcular_promedio()

print(f"\nEl promedio semanal (POO) es: {promedio_final_poo:.2f}°C")