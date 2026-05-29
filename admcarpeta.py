import os

def administrador_carpetas():
	while True:
		print("\n=== ADMINIATRADOR DE CARPETAS DESDE TERMINAL==")
		print("1. Mostras el directorio actual")
		print("2. crear una carpeta")
		print("3. listar de archivos")
		print("4. cambiar directorio ")
		print("5. Crear un archivo de texto")
		print("6. salir")

		opcion = input("\nSeleccione una opcion (1-6): ")

		if opcion == "1":
			print(f"\nRuta actual: {os.getcwd()}")
		elif opcion == "2":
			nombre_carpeta = input("\nNombre de la nueva  carpeta: ")
			try:
				os.mkdir(nombre_carpeta)
				print(f"-> carpeta ' {nombre_carpeta}' creada correctamente.")
			except FileExistsError:
				print("->Error la carpeta ya existe.")
		elif opcion == "3":
			print("n\[Archivos y carpetas en este directorio]:")
			try:
				elemento = os.listdir()
				for elementos in elementos:
					print(f" -{elemento}")
			except:
            	print("No se pudo listar el contenido.")

		elif opcion == "4":
			nueva_ruta = input ("\nEscriba la ruta a la que desea cambiar: ")
		try:
			os.chdir(nueva_ruta)
			print(f"Cambiado al directorio: {nueva_ruta}") 
		except:
			print("Directorio no encontrado.")


		else:
			print("Opcion invalida")

administrador_carpetas()

