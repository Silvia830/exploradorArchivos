import os

def administrador_carpetas():
    while True:
        # Estructura de menú interactivo para consola
        print("\n=== ADMINISTRADOR DE CARPETAS DESDE TERMINAL ===")
        print("1. Mostrar el directorio actual")
        print("2. Crear una carpeta")
        print("3. Listar archivos")
        print("4. Cambiar directorio")
        print("5. Crear un archivo de texto")
        print("6. Salir")
        
        opcion = input("\nSeleccione una opción (1-6): ")
        
        if opcion == "1":
            # os.getcwd() replica el comando 'pwd' de Linux
            print(f"\n[Ruta actual]: {os.getcwd()}")
            
        elif opcion == "2":
            nombre_carpeta = input("\nNombre de la nueva carpeta: ")
            try:
                # os.mkdir() replica el comando 'mkdir' de Linux
                os.mkdir(nombre_carpeta)
                print(f"-> Carpeta '{nombre_carpeta}' creada correctamente.")
            except FileExistsError:
                print("-> Error: La carpeta ya existe.")
                
        elif opcion == "3":
            print("\n[Archivos y carpetas en este directorio]:")
            # os.listdir() replica el comando 'ls' de Linux
            elementos = os.listdir()
            for elemento in elementos:
                print(f"  - {elemento}")
                
        elif opcion == "4":
            nueva_ruta = input("\nEscriba la ruta a la que desea cambiar: ")
            try:
                # os.chdir() replica el comando 'cd' de Linux
                os.chdir(nueva_ruta)
                print(f"-> Cambiado con éxito. Nueva ruta: {os.getcwd()}")
            except FileNotFoundError:
                print("-> Error: El directorio no existe.")
                
        elif opcion == "5":
            nombre_archivo = input("\nNombre del archivo de texto (ej: notas.txt): ")
            # os.system() ejecuta comandos nativos de la consola Linux
            # Usamos 'touch' que es el comando para crear archivos vacíos
            comando_linux = f"touch {nombre_archivo}"
            os.system(comando_linux)
            print(f"-> Comando Linux '{comando_linux}' ejecutado. Archivo creado.")
            
        elif opcion == "6":
            print("\nSaliendo del administrador. ¡Hasta luego!")
            break
            
        else:
            print("\nOpción incorrecta. Elija un número del 1 al 6.")

if __name__ == "__main__":
    administrador_carpetas()