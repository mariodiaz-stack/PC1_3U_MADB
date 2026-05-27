#                           Ejercicio No#3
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

# Tupla que contenga los salarios de los empleados
salario = (5500 , 6200 , 4800 , 7100 , 5900)
# Inicializamos la suma total
total = 0
# Recorremos la tupla y sumamos cada salario
for salario in salario:
    total += salario
# Mostramos el total acumulado
print(" Total de salario a pagar este mes: Q",total)