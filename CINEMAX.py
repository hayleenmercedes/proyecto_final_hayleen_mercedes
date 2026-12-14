print("===================" \
"CINEMAX" \
"===================")
cartelera = {
    "Lunes": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 1, "horario": "2:00 pm", "formato": "Normal"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 2, "horario": "4:30 pm", "formato": "3D"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 3, "horario": "6:00 pm", "formato": "4DX"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 4, "horario": "5:30 pm", "formato": "Normal"},
        {"pelicula": "El Final", "sala": 5, "horario": "8:00 pm", "formato": "CXC"},
    ],
    "Martes": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 3, "horario": "5:00 pm", "formato": "4DX"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 1, "horario": "7:00 pm", "formato": "Normal"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 2, "horario": "3:00 pm", "formato": "Normal"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 5, "horario": "6:30 pm", "formato": "3D"},
        {"pelicula": "El Final", "sala": 4, "horario": "9:00 pm", "formato": "Normal"},
    ],
    "Miércoles": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 4, "horario": "4:00 pm", "formato": "Normal"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 5, "horario": "2:30 pm", "formato": "CXC"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 1, "horario": "7:30 pm", "formato": "3D"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 2, "horario": "5:00 pm", "formato": "Normal"},
        {"pelicula": "El Final", "sala": 3, "horario": "8:30 pm", "formato": "4DX"},
    ],
    "Jueves": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 2, "horario": "6:30 pm", "formato": "3D"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 3, "horario": "3:30 pm", "formato": "Normal"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 4, "horario": "8:00 pm", "formato": "Normal"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 1, "horario": "2:00 pm", "formato": "4DX"},
        {"pelicula": "El Final", "sala": 5, "horario": "5:30 pm", "formato": "CXC"},
    ],
    "Viernes": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 5, "horario": "4:00 pm", "formato": "Normal"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 4, "horario": "7:00 pm", "formato": "3D"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 1, "horario": "5:30 pm", "formato": "CXC"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 3, "horario": "9:00 pm", "formato": "Normal"},
        {"pelicula": "El Final", "sala": 2, "horario": "2:30 pm", "formato": "4DX"},
    ],
    "Sábado": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 1, "horario": "3:00 pm", "formato": "Normal"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 2, "horario": "6:00 pm", "formato": "4DX"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 5, "horario": "8:30 pm", "formato": "3D"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 4, "horario": "4:30 pm", "formato": "Normal"},
        {"pelicula": "El Final", "sala": 3, "horario": "7:30 pm", "formato": "CXC"},
    ],
    "Domingo": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 3, "horario": "2:30 pm", "formato": "3D"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 5, "horario": "5:00 pm", "formato": "Normal"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 2, "horario": "7:00 pm", "formato": "CXC"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 1, "horario": "8:30 pm", "formato": "4DX"},
        {"pelicula": "El Final", "sala": 4, "horario": "4:00 pm", "formato": "Normal"},
    ],
}

salas = {
    1: ["1A", "1B", "1C", "1D", "1E"],
    2: ["1A", "1B", "1C", "1D", "1E"],
    3: ["1A", "1B", "1C", "1D", "1E"],
    4: ["1A", "1B", "1C", "1D", "1E"],
    5: ["1A", "1B", "1C", "1D", "1E"]
}

print("\nBienvenido a la cartelera de CineMax de la semana.\n")

print("\nLunes")
for pelicula in cartelera["Lunes"]:
    print(f"\n- {pelicula['pelicula']} en sala {pelicula['sala']} a las {pelicula['horario']} ({pelicula['formato']})")

print("\nMartes")
for pelicula in cartelera["Martes"]:
    print(f"\n- {pelicula['pelicula']} en sala {pelicula['sala']} a las {pelicula['horario']} ({pelicula['formato']})")

print("\nMiércoles")
for pelicula in cartelera["Miércoles"]:
    print(f"\n- {pelicula['pelicula']} en sala {pelicula['sala']} a las {pelicula['horario']} ({pelicula['formato']})")

print("\nJueves")
for pelicula in cartelera["Jueves"]:
    print(f"\n- {pelicula['pelicula']} en sala {pelicula['sala']} a las {pelicula['horario']} ({pelicula['formato']})")

print("\nViernes")
for pelicula in cartelera["Viernes"]:
    print(f"\n- {pelicula['pelicula']} en sala {pelicula['sala']} a las {pelicula['horario']} ({pelicula['formato']})")

print("\nSábado")
for pelicula in cartelera["Sábado"]:
    print(f"\n- {pelicula['pelicula']} en sala {pelicula['sala']} a las {pelicula['horario']} ({pelicula['formato']})")

print("\nDomingo")
for pelicula in cartelera["Domingo"]:
    print(f"\n- {pelicula['pelicula']} en sala {pelicula['sala']} a las {pelicula['horario']} ({pelicula['formato']})")

print("\nColoque su nombre por favor: ")
nombre = input()


while True:

    print("\nIngrese el día de la semana para ver la cartelera:\n")
    print("1. Lunes")
    print("2. Martes")
    print("3. Miércoles")
    print("4. Jueves")
    print("5. Viernes")
    print("6. Sábado")
    print("7. Domingo")


    dia = input("\nIngrese el número del día de la semana: ")
            
    if dia == "1":
        opcion = "Lunes"
        break

    elif dia == "2":
        opcion = "Martes"
        break

    elif dia == "3":
        opcion = "Miércoles"
        break

    elif dia == "4":
        opcion = "Jueves"
        break

    elif dia == "5":
        opcion = "Viernes"
        break

    elif dia == "6":
        opcion = "Sábado"
        break

    elif dia == "7":
        opcion = "Domingo"
        break

    else:
        print("Opcion incorrecta")
        continue

print(f"\nPelículas disponibles para el día seleccionado ({opcion}):")

for pelicula in cartelera[opcion]:
    print(f"\n- {pelicula['pelicula']}")
    print(f"Sala: {pelicula['sala']}")
    print(f"Horario: {pelicula['horario']}")
    print(f"Formato: {pelicula['formato']}")

while True:
    
    print("\n1. Resident Evil: Noche Cero")
    print("2. Avengers: Endgame (reestreno)")
    print("3. Los Juegos del Hambre: Sinsajo Pt. 2")
    print("4. Rápido y Furioso (reestreno)")
    print("5. El Final")

    pelicula = input("\nIngrese el número de la película que desea ver: ")
                
    if pelicula == "1":
        tipo = "Resident Evil: Noche Cero"
        break
            
    elif pelicula == "2":
        tipo = "Avengers: Endgame (reestreno)"
        break

    elif pelicula == "3":
        tipo = "Los Juegos del Hambre: Sinsajo Pt. 2"
        break
    elif pelicula == "4":
        tipo = "Rápido y Furioso (reestreno)"
        break

    elif pelicula == "5":
        tipo = "El Final"
        break

    else:
        print("Opcion incorrecta")
        continue

for funcion in cartelera[opcion]:

    if funcion["pelicula"] == tipo:

        print("\nHorario disponible:")
        print(f"1. {funcion['horario']} - Sala {funcion['sala']} ({funcion['formato']})")

        while True:
            seleccion = input("\nSeleccione el horario: ")

            if seleccion == "1":
                print("\nHORARIO SELECCIONADO CORRECTAMENTE")
                break

            else:
                print("Opción incorrecta. Intente nuevamente.")

        break    

print(f"\nInformación de la película seleccionada:")

for funcion in cartelera[opcion]:

    if funcion["pelicula"] == tipo:

        print(f"\nPelícula: {funcion['pelicula']}")
        print(f"Sala: {funcion['sala']}")
        print(f"Horario: {funcion['horario']}")
        print(f"Formato: {funcion['formato']}")

        asientos_reservados = []

        while True:


            print("\nAsientos disponibles:")

            for asiento in salas[funcion["sala"]]:

                if asiento in asientos_reservados:
                    print(f"{asiento}  X")

                else:
                    print(f"{asiento}  ·")

            asiento_seleccionado = input("\nIngrese el asiento que desea reservar: ")

            if asiento_seleccionado in salas[funcion["sala"]] and asiento_seleccionado not in asientos_reservados:

                print(f"¡Asiento {asiento_seleccionado} reservado con éxito!")
                asientos_reservados.append(asiento_seleccionado)

            else:
                print("Asiento no disponible o inexistente.")

            continuar = input("\n¿Desea reservar otro asiento? (si/no): ")

            if continuar.lower() == "no":
             break

print("\n¿Desea cancelar algún asiento reservado?")
cancelar = input("Escriba si o no: ").lower()

while cancelar == "si":

    if len(asientos_reservados) == 0:
        print("No tiene asientos reservados para cancelar.")
        break

    print("\nSus asientos reservados son:")

    for asiento in asientos_reservados:
        print(asiento)

    asiento_cancelar = input("Ingrese el asiento que desea cancelar: ").upper()

    if asiento_cancelar in asientos_reservados:
        asientos_reservados.remove(asiento_cancelar)
        print(f"El asiento {asiento_cancelar} ha sido cancelado.")

    else:
        print("Ese asiento no se encuentra entre sus reservas.")

    cancelar = input("\n¿Desea cancelar otro asiento? (si/no): ").lower()

print("\nGracias por su compra. ¡Disfrute de la película!")