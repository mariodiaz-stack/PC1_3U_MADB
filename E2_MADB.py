#                           Ejercicio No#2
#                                 MADB
# Colocamos nombre con el color deseado
import pyfiglet
from colorama import init, Fore, Back, Style
from rich.console import Console
titulo = pyfiglet.figlet_format("Alexander")
init()
print(Fore.GREEN + titulo + Style.RESET_ALL)
print(Fore.RED)

import pyfiglet
# Generar el texto en forma de arte ASCII
titulo = pyfiglet.figlet_format("INTELAF")
print(titulo)

# Creamos una tupla de tuplas, cada una con nombre y precio de producto
productos = (("Laptop", 6500), ("Monitor", 1800), ("Teclado", 250), ("Mouse", 120),("Pedales",2195),("Maus",1161)
             ,("Reloj Smart",555),("Tablet",3462),("Audifonos",1958),("Bosina",677))

# Mostramos titulo del listado
print(" 🧾 Lista de productos tecnológicos disponibles:")

# Recorremos la tupla principal con un ciclo
for producto, precio in productos:
      # Imprimimos cada producto con su precio formateado
      print(f"- {producto}: Q{precio}")