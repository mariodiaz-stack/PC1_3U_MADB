#                           Ejercicio No#1
#                                 MADB
# Colocamos nombre con el color deseado
import pyfiglet
from colorama import init, Fore, Back, Style
from rich.console import Console
titulo = pyfiglet.figlet_format("Alexander")
init()
print(Fore.GREEN + titulo + Style.RESET_ALL)
print(Fore.RED)

# Creamos una tupla con los nombres de los empleados a autorizar
empleados_autorizados = ("Flor","Monica","Camila","Rene","Abigail","Alexander","Mateo","Diego","Angel","Damian")

# Mensaje de bienvenida al sistema
print(" ✅ Verificasion de acceso al sistema")

# Solicitamos el nombre del usuario
nombre = input(" 🧾 Ingrese su nombre: ")

# Verificamos si el nombre esta dentro de la tupla
if nombre in empleados_autorizados:
    # Si esta damos acceso
    print(f"✅🧾 Acceso concedido a {nombre} ")
else:
    # Si no esta, denegado acesso
    print(" 🧾❎ Acceso denagado. Usuario no autorizado.")

