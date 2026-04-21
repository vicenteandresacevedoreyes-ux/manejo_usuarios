# Importa todas las clases y métodos del archivo DatabaseMD5
from DatabaseMD5 import *
# Importa la función system para limpiar la pantalla de la consola
from os import system

# Crea una instancia de la clase DatabaseMD5 para manejar la base de datos
db=DatabaseMD5()

# Bucle infinito para mostrar el menú principal
while True:
    # Solicita al usuario que elija una opción del menú
    elige=input('\nElija:\n\
        Crear un usuario nuevo (c)\n\
        Ingresar a plataforma (i)\n\
        Fin (f)\n=>')
    # Si el usuario elige 'c', crea un nuevo usuario
    if elige=='c':
        db.agregarUsuario()  # Llama al método para agregar un usuario
    # Si el usuario elige 'i', intenta ingresar a la plataforma
    elif elige=='i':
        db.ingreso()  # Llama al método para validar credenciales e ingresar
    # Si el usuario elige 'f', finaliza el programa
    elif elige=='f':
        print('Fin')  # Muestra mensaje de finalización
        db.cerrarBD()  # Cierra la conexión con la base de datos
        break  # Sale del bucle while
    # Si el usuario ingresa una opción no válida
    else:
        print('Opción incorrecta')  # Muestra mensaje de error
   
    # Pausa el programa hasta que el usuario pulse Enter
    input('Pulse Enter para continuar...')
    # Limpia la pantalla de la consola (en Windows usa 'cls')
    system('cls')
