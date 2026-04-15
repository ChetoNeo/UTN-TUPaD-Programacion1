#Ejercicio 1
nombre = input("Ingrese el nombre del cliente: ")

while nombre == "" or not nombre.isalpha():
    nombre = input("Error. Ingrese solo letras para el nombre: ")

cantidad = input("Ingrese la cantidad de productos: ")

while not cantidad.isdigit() or int(cantidad) <= 0:
    cantidad = input("Error. Ingrese un número entero mayor a 0: ")

cantidad = int(cantidad)

total_sin_descuento = 0
total_con_descuento = 0

for i in range(1, cantidad + 1):

    precio = input(f"Producto {i} - Precio: ")

    while not precio.isdigit():
        precio = input("Error. Ingrese un precio válido: ")

    precio = int(precio)

    descuento = input("Descuento (S/N): ").lower()

    while descuento != "s" and descuento != "n":
        descuento = input("Error. Ingrese S o N: ").lower()

    total_sin_descuento += precio

    if descuento == "s":
        precio_desc = precio * 0.9
    else:
        precio_desc = precio

    total_con_descuento += precio_desc

ahorro = total_sin_descuento - total_con_descuento
promedio = total_con_descuento / cantidad

print(f"\nCliente: {nombre}")
print(f"Total sin descuentos: ${total_sin_descuento}")
print(f"Total con descuentos: ${total_con_descuento:.2f}")
print(f"Ahorro: ${ahorro:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")

#Ejercicio 2
usuario_correcto = "alumno"
clave_correcta = "python123"

intentos = 1
acceso = False

while intentos <= 3 and not acceso:

    usuario = input(f"Intento {intentos}/3 - Usuario: ")
    clave = input("Clave: ")

    if usuario == usuario_correcto and clave == clave_correcta:
        print("Acceso concedido.")
        acceso = True
    else:
        print("Error: credenciales inválidas.")
        intentos += 1

if not acceso:
    print("Cuenta bloqueada.")

while acceso:

    print("\n1) Estado  2) Cambiar clave  3) Mensaje  4) Salir")
    opcion = input("Opción: ")

    if not opcion.isdigit():
        print("Error: ingrese un número válido.")
        continue

    opcion = int(opcion)

    if opcion < 1 or opcion > 4:
        print("Error: opción fuera de rango.")
        continue

    if opcion == 1:
        print("Inscripto")

    elif opcion == 2:
        nueva = input("Nueva clave: ")

        if len(nueva) < 6:
            print("Error: mínimo 6 caracteres.")
            continue

        confirmar = input("Confirmar clave: ")

        if nueva != confirmar:
            print("Error: las claves no coinciden.")
        else:
            clave_correcta = nueva
            print("Clave cambiada correctamente.")

    elif opcion == 3:
        print("¡Seguí practicando Python, cada línea te hace mejor programador!")

    elif opcion == 4:
        print("Saliendo del sistema...")
        break

#Ejercicio 3
operador = input("Nombre del operador: ")

while operador == "" or not operador.isalpha():
    operador = input("Error. Ingrese solo letras: ")

lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""

while True:

    print("\n1) Reservar turno")
    print("2) Cancelar turno")
    print("3) Ver agenda del día")
    print("4) Ver resumen general")
    print("5) Cerrar sistema")

    opcion = input("Opción: ")

    if not opcion.isdigit():
        print("Error: ingrese un número válido.")
        continue

    opcion = int(opcion)

    if opcion < 1 or opcion > 5:
        print("Error: opción fuera de rango.")
        continue

    if opcion == 1:

        dia = input("Elegir día (1=Lunes, 2=Martes): ")

        while not dia.isdigit() or (dia != "1" and dia != "2"):
            dia = input("Error. Elegir día (1=Lunes, 2=Martes): ")

        nombre = input("Nombre del paciente: ")

        while nombre == "" or not nombre.isalpha():
            nombre = input("Error. Ingrese solo letras: ")

        if dia == "1":

            if nombre == lunes1 or nombre == lunes2 or nombre == lunes3 or nombre == lunes4:
                print("Error: paciente ya tiene turno ese día.")

            elif lunes1 == "":
                lunes1 = nombre
                print("Turno asignado (Lunes - Turno 1)")

            elif lunes2 == "":
                lunes2 = nombre
                print("Turno asignado (Lunes - Turno 2)")

            elif lunes3 == "":
                lunes3 = nombre
                print("Turno asignado (Lunes - Turno 3)")

            elif lunes4 == "":
                lunes4 = nombre
                print("Turno asignado (Lunes - Turno 4)")

            else:
                print("No hay turnos disponibles el lunes.")

        else:

            if nombre == martes1 or nombre == martes2 or nombre == martes3:
                print("Error: paciente ya tiene turno ese día.")

            elif martes1 == "":
                martes1 = nombre
                print("Turno asignado (Martes - Turno 1)")

            elif martes2 == "":
                martes2 = nombre
                print("Turno asignado (Martes - Turno 2)")

            elif martes3 == "":
                martes3 = nombre
                print("Turno asignado (Martes - Turno 3)")

            else:
                print("No hay turnos disponibles el martes.")

    elif opcion == 2:

        dia = input("Elegir día (1=Lunes, 2=Martes): ")

        while not dia.isdigit() or (dia != "1" and dia != "2"):
            dia = input("Error. Elegir día (1=Lunes, 2=Martes): ")

        nombre = input("Nombre del paciente: ")

        while nombre == "" or not nombre.isalpha():
            nombre = input("Error. Ingrese solo letras: ")

        cancelado = False

        if dia == "1":

            if nombre == lunes1:
                lunes1 = ""
                cancelado = True
            elif nombre == lunes2:
                lunes2 = ""
                cancelado = True
            elif nombre == lunes3:
                lunes3 = ""
                cancelado = True
            elif nombre == lunes4:
                lunes4 = ""
                cancelado = True

        else:

            if nombre == martes1:
                martes1 = ""
                cancelado = True
            elif nombre == martes2:
                martes2 = ""
                cancelado = True
            elif nombre == martes3:
                martes3 = ""
                cancelado = True

        if cancelado:
            print("Turno cancelado.")
        else:
            print("Paciente no encontrado.")

    elif opcion == 3:

        dia = input("Elegir día (1=Lunes, 2=Martes): ")

        while not dia.isdigit() or (dia != "1" and dia != "2"):
            dia = input("Error. Elegir día (1=Lunes, 2=Martes): ")

        if dia == "1":

            print("\nAgenda Lunes")

            print("Turno 1:", lunes1 if lunes1 != "" else "(libre)")
            print("Turno 2:", lunes2 if lunes2 != "" else "(libre)")
            print("Turno 3:", lunes3 if lunes3 != "" else "(libre)")
            print("Turno 4:", lunes4 if lunes4 != "" else "(libre)")

        else:

            print("\nAgenda Martes")

            print("Turno 1:", martes1 if martes1 != "" else "(libre)")
            print("Turno 2:", martes2 if martes2 != "" else "(libre)")
            print("Turno 3:", martes3 if martes3 != "" else "(libre)")

    elif opcion == 4:

        ocupados_lunes = 0
        ocupados_martes = 0

        if lunes1 != "":
            ocupados_lunes += 1
        if lunes2 != "":
            ocupados_lunes += 1
        if lunes3 != "":
            ocupados_lunes += 1
        if lunes4 != "":
            ocupados_lunes += 1

        if martes1 != "":
            ocupados_martes += 1
        if martes2 != "":
            ocupados_martes += 1
        if martes3 != "":
            ocupados_martes += 1

        libres_lunes = 4 - ocupados_lunes
        libres_martes = 3 - ocupados_martes

        print("\nResumen:")
        print("Lunes - Ocupados:", ocupados_lunes, "Libres:", libres_lunes)
        print("Martes - Ocupados:", ocupados_martes, "Libres:", libres_martes)

        if ocupados_lunes > ocupados_martes:
            print("Día con más turnos: Lunes")
        elif ocupados_martes > ocupados_lunes:
            print("Día con más turnos: Martes")
        else:
            print("Empate en cantidad de turnos")

    elif opcion == 5:
        print("Sistema cerrado.")
        break

#Ejercicio 4
energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""

racha_forzar = 0

agente = input("Nombre del agente: ")

while agente == "" or not agente.isalpha():
    agente = input("Error. Ingrese solo letras: ")

print(f"\nAgente {agente}, misión iniciada.")

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:

    if alarma and tiempo <= 3 and cerraduras_abiertas < 3:
        print("Sistema bloqueado por alarma. Misión fallida.")
        break

    print("\n------ ESTADO ------")
    print("Energía:", energia)
    print("Tiempo:", tiempo)
    print("Cerraduras abiertas:", cerraduras_abiertas)
    print("Alarma:", "ON" if alarma else "OFF")
    print("--------------------")

    print("\n1) Forzar cerradura")
    print("2) Hackear panel")
    print("3) Descansar")

    opcion = input("Opción: ")

    while not opcion.isdigit():
        opcion = input("Error. Ingrese un número válido: ")

    opcion = int(opcion)

    if opcion < 1 or opcion > 3:
        print("Opción fuera de rango.")
        continue

    if opcion == 1:

        energia -= 20
        tiempo -= 2
        racha_forzar += 1

        # regla anti-spam
        if racha_forzar >= 3:
            alarma = True
            print("La cerradura se trabó. ¡Alarma activada!")
            racha_forzar = 0

        else:

            # riesgo si energía baja
            if energia < 40:
                numero = input("Riesgo de alarma. Elegí número (1-3): ")

                while not numero.isdigit() or int(numero) < 1 or int(numero) > 3:
                    numero = input("Error. Elegí número (1-3): ")

                if numero == "3":
                    alarma = True
                    print("¡Alarma activada!")

            if not alarma:
                cerraduras_abiertas += 1
                print("Cerradura abierta.")

    elif opcion == 2:

        energia -= 10
        tiempo -= 3
        racha_forzar = 0

        print("Hackeando panel...")

        for paso in range(1, 5):
            print("Progreso paso", paso)
            codigo_parcial += "A"

        print("Código parcial:", codigo_parcial)

        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas += 1
            print("El sistema liberó una cerradura.")

    elif opcion == 3:

        tiempo -= 1
        energia += 15
        racha_forzar = 0

        if energia > 100:
            energia = 100

        if alarma:
            energia -= 10
            print("La alarma drena energía extra.")

        print("Descanso completado.")

if cerraduras_abiertas == 3:
    print("\n¡VICTORIA! Abriste la bóveda.")
elif energia <= 0 or tiempo <= 0:
    print("\nDERROTA. Te quedaste sin recursos.")

#Ejercicio 5
print("--- BIENVENIDO A LA ARENA ---")

nombre = input("Nombre del Gladiador: ")

while nombre == "" or not nombre.isalpha():
    print("Error: Solo se permiten letras.")
    nombre = input("Nombre del Gladiador: ")

vida_jugador = 100        # int
vida_enemigo = 100        # int
pociones = 3              # int
danio_pesado = 15         # int
danio_enemigo = 12        # int
turno_gladiador = True    # boolean

print("\n=== INICIO DEL COMBATE ===")

while vida_jugador > 0 and vida_enemigo > 0:

    if turno_gladiador:

        print("\n=== NUEVO TURNO ===")
        print(f"{nombre} (HP: {vida_jugador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {pociones}")

        print("Elige acción:")
        print("1. Ataque Pesado")
        print("2. Ráfaga Veloz")
        print("3. Curar")

        opcion = input("Opción: ")

        while not opcion.isdigit():
            print("Error: Ingrese un número válido.")
            opcion = input("Opción: ")

        opcion = int(opcion)

        while opcion < 1 or opcion > 3:
            print("Error: opción fuera de rango.")
            opcion = input("Opción: ")

            while not opcion.isdigit():
                print("Error: Ingrese un número válido.")
                opcion = input("Opción: ")

            opcion = int(opcion)


        if opcion == 1:

            if vida_enemigo < 20:
                danio = danio_pesado * 1.5   # float
                print("¡Golpe Crítico!")
            else:
                danio = danio_pesado

            vida_enemigo -= danio
            print(f"¡Atacaste al enemigo por {danio} puntos de daño!")


        elif opcion == 2:

            print(">> ¡Inicias una ráfaga de golpes!")

            for i in range(3):
                vida_enemigo -= 5
                print("> Golpe conectado por 5 de daño")

        elif opcion == 3:

            if pociones > 0:
                vida_jugador += 30
                pociones -= 1
                print("¡Usaste una poción! Recuperaste 30 HP.")
            else:
                print("¡No quedan pociones!")

        turno_gladiador = False

    else:

        if vida_enemigo > 0:
            vida_jugador -= danio_enemigo
            print(f">> ¡El enemigo contraataca por {danio_enemigo} puntos!")

        turno_gladiador = True

print("\n=== FIN DEL COMBATE ===")

if vida_jugador > 0:
    print(f"¡VICTORIA! {nombre} ha ganado la batalla.")
else:
    print("DERROTA. Has caído en combate.")