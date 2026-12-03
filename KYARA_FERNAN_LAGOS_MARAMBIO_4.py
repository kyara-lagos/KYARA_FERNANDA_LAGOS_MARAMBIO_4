

def validar_apodo(apodo):
    return len(apodo.strip()) > 0


def validar_meses(meses):
    return isinstance(meses, int) and meses > 0


def validar_temperatura(temperatura):
    return isinstance(temperatura, float) and temperatura >30.0


def mostrar_menu():
    """Muestra las opciones del menú principal en pantalla."""
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Regristar mascota")
    print("2. Consular  mascota")
    print("3. Dar de baja  mascota")
    print("4. Actualizar estado")
    print("5. lista de  mascotas")
    print("6. Salir")
    print("=====================================")


def leer_opcion():
    opcion = 0
    opcion_valida = False

    while not opcion_valida:
        try:
            opcion = int(input("Seleccione una opción (1-6): "))
            if 1 <= opcion <= 6:
                opcion_valida = True
            else:
                print("Error: Debe ingresar un número entre 1 y 6.")
        except ValueError:
            print("Error: Entrada inválida. Por favor, ingrese un número entero.")

    return opcion


def agregar_mascota(lista_mascotas):
    apodo = input("Ingrese el apodo de la mascota: ")
    if not validar_apodo(apodo):
        print("Error: El apodo no puede estar vacío ni ser solo espacios en blanco.")
        return

    try:
        meses = int(input("Ingrese los meses  de la mascota (meses): "))
    except ValueError:
        print("Error: Los meses debe ser un número entero válido.")
        return

    if not validar_meses(meses):
        print("Error: los meses debe ser mayor que cero.")
        return

def validar_temperatura(temperatura):
    try:
            temperatura = float(input("Ingrese la temperatura coporal de la mascota  (°C): "))
    except ValueError:
        print("Error: La temperatura debe ser un numero decimal valido.")
        return

    if not validar_temperatura(temperatura):
        print("Error: La temperatura debe ser mayor que 30.0 °C.")
        return

    mascota = {
        "apodo": nombre.strip(),
        "edad": edad,
        "peso": peso,
        "adoptado": False
    }
    lista_mascotas.append(mascota)
    print(f"Mascota '{mascota['nombre']}' registrada exitosamente.")


def buscar_mascota(lista_mascotas, nombre_buscar):
    for i in range(len(lista_mascotas)):
        if lista_mascotas[i]["apodo"] == apodo_buscar:
            return i
    return -1


def valiadar_vacunado(lista_mascotas):
    for mascota in lista_mascotas:
        if mascota["vacunado"]:
            mascota["vacunado"] = True
        else:
            mascota["vacunado"] = False


def mostrar_mascotas(lista_mascotas):
    """Actualiza estados y muestra todas las mascotas con el formato requerido."""
    actualizar_estado(lista_mascotas)
    print("\n=== LISTA DE MASCOTAS ===\n")

    if not lista_mascotas:
        print("No hay mascotas registradas en el sistema.")
        return

    for mascota in lista_mascotas:
        estado_texto = "ADOPTADO" if mascota["adoptado"] else "EN ADOPCION"
        print(f"Nombre: {mascota['nombre']}")
        print(f"Edad: {mascota['edad']}")
        print(f"Peso: {mascota['peso']}")
        print(f"Estado: {estado_texto}")
        print("********************************************")

def main():
    mascotas = []
    opcion = 0

    while opcion != 6:
        mostrar_menu()
        opcion = leer_opcion()

        if opcion == 1:
            agregar_mascota(mascotas)

        elif opcion == 2:
            apodo = input("Ingrese el apodo de la mascota a buscar: ")
            posicion = buscar_mascota(mascotas, apodo)
            if posicion != -1:
                m = mascotas[posicion]
                estado = "Vacunado" if m["VACUNADO"] else "PENDIENTE VACUNA"
                print(f"\nMascota encontrada en la posición {posicion}:")
                print(f"apodo: {m['apodo']} | meses: {m['meses']} | temperatura: {m['temperatura']} | Estado: {vacunado}")
            else:
                print(f"No se encontró ninguna mascota con el APODO '{apodo}'.")

        elif opcion == 3:
            apodo = input("Ingrese el apodo de la mascota que quiera dar de baja: ")
            posicion = buscar_mascota(mascotas, apodo)
            if posicion != -1:
                dar_de_baja = mascotas.pop(posicion)
                print(f"La mascota '{"dar de baja" ['apodo']}' ha sido dada de baja.")
            else:
                print(f"La mascota '{apodo}' no se encuentra registrada.")

        elif opcion == 4:
            actualizar_estado(mascotas)
            print("Estados de vacuna actualizados correctamente.")

        elif opcion == 5:
            mostrar_mascotas(mascotas)

        elif opcion == 6:
            print("Gracias por utilizar el sistema veterinario. ¡Hasta pronto!")


if __name__ == "__main__":
    main()