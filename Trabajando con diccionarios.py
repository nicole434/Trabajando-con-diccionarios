def menu():
    print("\n--- MENÚ ---")
    print("1. Agregar estudiante")
    print("2. Agregar nota a estudiante")
    print("3. Mostrar registro completo")
    print("4. Mostrar promedio de un estudiante")
    print("5. Salir")

estudiantes = {}

while True:
    menu()
    opcion = input("Elige una opción: ")

    # 1. Agregar estudiante
    if opcion == "1":
        nombre = input("Nombre del estudiante: ")
        if nombre not in estudiantes:
            estudiantes[nombre] = []
            print(f"Estudiante {nombre} agregado correctamente.")
        else:
            print("El estudiante ya existe en el registro.")

    # 2. Agregar nota
    elif opcion == "2":
        nombre = input("Nombre del estudiante: ")
        if nombre in estudiantes:
            if len(estudiantes[nombre]) < 5:
                nota = float(input("Ingrese la nota: "))
                estudiantes[nombre].append(nota)
                print(f"Nota {nota} agregada a {nombre}.")
            else:
                print("Este estudiante ya tiene el máximo de 5 notas.")
        else:
            print("El estudiante no existe.")

    # 3. Mostrar registro completo
    elif opcion == "3":
        if estudiantes:
            for nombre, notas in estudiantes.items():
                lista_notas = " ".join([str(n) for n in notas])
                print(f"{nombre}: {lista_notas}")
        else:
            print("No hay estudiantes registrados.")

    # 4. Promedio de un estudiante
    elif opcion == "4":
        nombre = input("Nombre del estudiante: ")
        if nombre in estudiantes:
            if estudiantes[nombre]:
                promedio = sum(estudiantes[nombre]) / len(estudiantes[nombre])
                print(f"Promedio de {nombre}: {promedio:.2f}")
            else:
                print("El estudiante no tiene notas registradas.")
        else:
            print("El estudiante no existe.")

    # 5. Salir
    elif opcion == "5":
        print("Saliendo del programa...")
        break

    else:
        print("Opción inválida. Intente nuevamente.")


