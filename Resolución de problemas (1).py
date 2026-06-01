# Importamos Counter desde collections
# Counter sirve para contar automáticamente
# cuántas veces aparece cada letra
from collections import Counter


# Clase principal (Clase Padre)
class Genetica:

    # Constructor
    # Aquí guardamos la palabra usando encapsulamiento
    def __init__(self, palabra):

        # Atributo privado
        # Se guarda en mayúsculas
        self.__palabra = palabra.upper()


    # Método para obtener la palabra
    # Esto ayuda al encapsulamiento
    def obtener_palabra(self):
        return self.__palabra


    # Método que genera el ADN
    def generar_adn(self):

        # Contamos letras
        conteo = Counter(self.__palabra)

        # Variable resultado
        resultado = ""

        # Conjunto para evitar repetir letras
        letras_vistas = set()

        # Recorremos la palabra
        for letra in self.__palabra:

            # Si la letra no ha sido usada
            if letra not in letras_vistas:

                # Agregamos letra y cantidad
                resultado += f"{letra}{conteo[letra]}"

                # Marcamos la letra como usada
                letras_vistas.add(letra)

        # Regresamos el resultado
        return resultado


    # Método para imprimir
    def imprimir_adn(self):

        print(self.generar_adn())



# Clase hija
# Aquí aplicamos HERENCIA
class GeneticaColor(Genetica):


    # Constructor
    def __init__(self, palabra, color):

        # Llamamos al constructor de la clase padre
        super().__init__(palabra)

        # Nuevo atributo
        self.color = color


    # POLIMORFISMO
    # Modificamos el método imprimir_adn
    def imprimir_adn(self):

        print(f"ADN en color {self.color}:")
        print(self.generar_adn())



# Texto de entrada
New_ADN = "sjjdfjsjrjsjfjdrj"


# Creamos objeto de la clase hija
NEW = GeneticaColor(New_ADN, "Azul")


# Llamamos al método
NEW.imprimir_adn()