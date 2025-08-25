dia_fechas = input("Ingrese el día por su nombre (ej. lunes, martes, etc.), la fecha por número utilizando la siguiente forma DD/MM ")
dia_semana = dia_fechas.split("/")
nombre_dia = dia_semana[0]
print(dia_semana)
nombre_dia = nombre_dia.split()
numero_dia=int(nombre_dia[1])
nombre_dia=nombre_dia[0]
numero_mes = int(dia_semana[1])
if numero_dia <= 00 or numero_dia>=32 :
    print("Error de tipeo, el día debe ser mayor que 0 y menor que 32")
elif numero_mes <=0 or numero_mes >= 13 :
    print("Error de tipeo, el mes debe ser mayor que 0 y menor que 13")

nombre_dia = nombre_dia.upper()
if nombre_dia == "LUNES" or nombre_dia == "MARTES" or nombre_dia == "MIERCOLES" :
    print("se realizaron exámenes ")
    cantidad_alumnos = input("ingrese la cantidad de alumnos aprobados y no aprobados")
    cantidad_alumnos=cantidad_alumnos.strip()
    cantidad_alumnos = cantidad_alumnos.split()
    cantidad_alumnos[0] = float(cantidad_alumnos[0])
    cantidad_alumnos[1] = float(cantidad_alumnos[1])
    porcentaje_aprobados= (cantidad_alumnos[0]/(cantidad_alumnos[0]+cantidad_alumnos[1]))*100
    print("El porcentaje de aprobados es del " + str(porcentaje_aprobados) + "%")

if nombre_dia == "JUEVES" :
    asistencia=input("ingrese el porcentaje de asistencia solo con números")
    if float(asistencia) > 50 :
        print("Asistió la mayoría")
    else : 
        print("No asistió la mayoría")

if nombre_dia == "VIERNES" :
    if numero_dia == 1 and numero_mes == 1 or numero_dia == 1 and numero_mes == 7:
        print("Comienza un nuevo ciclo")
    cantidad_alumnos=input("ingrese la cantidad de alumnos del nuevo ciclo y su arancel por alumno: ")
    cantidad_alumnos= cantidad_alumnos.strip()
    cantidad_alumnos= cantidad_alumnos.split()
    arancel = float(cantidad_alumnos[1])
    cantidad_alumnos = int(cantidad_alumnos[0])
    ingreso_total = cantidad_alumnos*arancel
    print("El ingreso total es de: $" + str(ingreso_total))