#                           Ejercicio No#5
#                                 MADB
# Colocamos nombre con el color deseado
import pyfiglet
from colorama import init, Fore, Back, Style
from rich.console import Console
titulo = pyfiglet.figlet_format("Alexander")
init()
print(Fore.GREEN + titulo + Style.RESET_ALL)
print(Fore.RED)

# Tupla que contiene las opciones del menú como pares (código, descripción)
menu_soporte = (
    ("1", "🧾Ver tickets abiertos"),
    ("2", "🧾Registrar nuevo ticket"),
    ("3", "🖖Cerrar ticket"),
    ("4", "❎Salir del sistema")
)
# Titulo del sistema
print("\n🧾💻 Menú de Soporte Técnico")

# Mostramos cada opción usando un ciclo
for codigo, descripcion in menu_soporte:
    print(f"{codigo}. {descripcion}")

# Iniciamos un bucle para que el usuario ineractue
while True:
    # solisitamos una opcion
    opcion = input(" 🖥️Seleccione una opcion (1-4): ")

    # Evaluamos cada opcion usando condicionales
    if opcion == "1":
        print(" 🧾Mostramos tickets abiertos....")
    elif opcion == "2":
        print(" 💻🧾Iniciando registro de nuevo ticket...")
    elif opcion == "3":
        print(" ❎🧾Ticket cerrado correctamentre...")
    elif opcion == "4":
        print("🖖 Saliendo del sistema.... gracias vuelva pronto....")
        break # Salimos del bucle
    else:
        print(" ❎Opcion invalida ... Intentelo mas tarde")