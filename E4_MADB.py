#                           Ejercicio No#4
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

# Definimos tuplas con los nombres de empleados presentes por dia
Lunes = ("Alexander", "Camila", "Flor","Mateo","Rene")
martes = ("Alexander", "Camila", "Flor","Mateo","Rene")
miercoles = ("Alexander", "Camila", "Flor","Mateo","Rene")
jueves = ("Alexander", "Camila", "Flor","Mateo","Rene")
viernes = ("Alexander", "Camila", "Flor","Mateo","Rene")
# Solicitamos al usuario el nombre del empleado a revisar
nombre = input(" 💻👱‍♀️Ingrese el nombre del empleado para revisar su asistencia: ")
# Inicializamos el contador de días presente
presente = 0
# Verificamos si el empleado
if nombre in Lunes:
    presente += 1
if nombre in martes:
    presente += 1
if nombre in miercoles:
    presente += 1
if nombre in jueves:
    presente += 1
if nombre in viernes:
    presente += 1
# Mostramos cuantos dias asistio el empleado
print(f" {nombre} asistio {presente} dias esta semana. ")