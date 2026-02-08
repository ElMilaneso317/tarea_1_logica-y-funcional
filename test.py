#Ejercicio 1 
# Datos de entrada
ventas = [
    ("Ana", "Enero", "Laptop", 2, 15000),
    ("Luis", "Enero", "Mouse", 10, 250),
    ("Ana", "Febrero", "Laptop", 1, 15000),
    ("Luis", "Febrero", "Teclado", 5, 800),
    ("Ana", "Enero", "Mouse", 3, 250)
]

# Actividad 1: Calcular el total de ingresos por empleado
ingresos_por_empleado = {}
for venta in ventas:
    empleado, _, _, cantidad, precio = venta
    ingreso = cantidad * precio
    if empleado in ingresos_por_empleado:
        ingresos_por_empleado[empleado] += ingreso
    else:
        ingresos_por_empleado[empleado] = ingreso
print("Ingresos por empleado:", ingresos_por_empleado)

# Actividad 2: Obtener un conjunto con los productos únicos vendidos
productos_unicos = set(venta[2] for venta in ventas)
print("Productos únicos vendidos:", productos_unicos)

# Actividad 3: Crear un diccionario con el total de ingresos por mes
ingresos_por_mes = {}
for venta in ventas:
    _, mes, _, cantidad, precio = venta
    ingreso = cantidad * precio
    if mes in ingresos_por_mes:
        ingresos_por_mes[mes] += ingreso
    else:
        ingresos_por_mes[mes] = ingreso
print("Ingresos por mes:", ingresos_por_mes)

# Actividad 4: Determinar qué empleado generó mayores ingresos
empleado_max_ingreso = max(ingresos_por_empleado, key=ingresos_por_empleado.get)
max_ingreso = ingresos_por_empleado[empleado_max_ingreso]
print("Empleado con mayores ingresos:", empleado_max_ingreso, "con ingresos de", max_ingreso)

#Ejercicio 2
# Datos de entrada
asistencias = [
    ("Matemáticas", "Juan", "2024-09-01"),
    ("Matemáticas", "Ana", "2024-09-01"),
    ("Física", "Juan", "2024-09-01"),
    ("Matemáticas", "Juan", "2024-09-02"),
    ("Física", "Ana", "2024-09-02")
]

# Actividad 1: Crear un diccionario donde cada asignatura tenga un conjunto de alumnos que asistieron
asignaturas_alumnos = {}
for asistencia in asistencias:
    asignatura, alumno, _ = asistencia
    if asignatura in asignaturas_alumnos:
        asignaturas_alumnos[asignatura].add(alumno)
    else:
        asignaturas_alumnos[asignatura] = {alumno}
print("Asignaturas y alumnos que asistieron:", asignaturas_alumnos)

# Actividad 2: Calcular cuántos días distintos asistió cada alumno
dias_asistencia_alumno = {}
for asistencia in asistencias:
    _, alumno, fecha = asistencia
    if alumno in dias_asistencia_alumno:
        dias_asistencia_alumno[alumno].add(fecha)
    else:
        dias_asistencia_alumno[alumno] = {fecha}
dias_distintos_por_alumno = {alumno: len(fechas) for alumno, fechas in dias_asistencia_alumno.items()}
print("Días distintos que asistió cada alumno:", dias_distintos_por_alumno)

# Actividad 3: Identificar al alumno con mayor número de asistencias totales
asistencias_por_alumno = {}
for asistencia in asistencias:
    _, alumno, _ = asistencia
    if alumno in asistencias_por_alumno:
        asistencias_por_alumno[alumno] += 1
    else:
        asistencias_por_alumno[alumno] = 1
alumno_max_asistencias = max(asistencias_por_alumno, key=asistencias_por_alumno.get)
max_asistencias = asistencias_por_alumno[alumno_max_asistencias]
print("Alumno con mayor número de asistencias:", alumno_max_asistencias, "con", max_asistencias, "asistencias")



#Ejercicio 4 
# Datos de ejemplo
logs = [
    ("192.168.1.1", "/home", "Chrome"),
    ("192.168.1.2", "/login", "Firefox"),
    ("192.168.1.1", "/dashboard", "Chrome"),
    ("192.168.1.3", "/home", "Edge"),
    ("192.168.1.2", "/home", "Firefox")
]

# 1. Crear un diccionario donde cada IP tenga un conjunto de URLs visitadas.
ip_urls = {}
for ip, url, _ in logs:
    if ip not in ip_urls:
        ip_urls[ip] = set()
    ip_urls[ip].add(url)
print("IPs y URLs visitadas:")
print(ip_urls)

# 2. Calcular cuántas veces se visitó cada URL.
url_visitas = {}
for _, url, _ in logs:
    if url not in url_visitas:
        url_visitas[url] = 0
    url_visitas[url] += 1
print("\nVisitas por URL:")
print(url_visitas)

# 3. Determinar cuál fue el navegador más utilizado.
navegadores = {}
for _, _, navegador in logs:
    if navegador not in navegadores:
        navegadores[navegador] = 0
    navegadores[navegador] += 1
navegador_mas_usado = max(navegadores, key=navegadores.get)
print("\nNavegador más utilizado:")
print(navegador_mas_usado)

# 4. Obtener una lista ordenada de IPs únicas.
ips_unicas = sorted(set(ip for ip, _, _ in logs))
print("\nIPs únicas ordenadas:")
print(ips_unicas)



#Ejercicio 5 
# Datos de ejemplo
partidas = [
    ("Alex", "Bosque", 120),
    ("Luis", "Desierto", 90),
    ("Alex", "Bosque", 150),
    ("Ana", "Ciudad", 200),
    ("Luis", "Bosque", 110)
]

# 1. Calcular el total de puntos por jugador
puntos_por_jugador = {}
for jugador, _, puntos in partidas:
    if jugador in puntos_por_jugador:
        puntos_por_jugador[jugador] += puntos
    else:
        puntos_por_jugador[jugador] = puntos
print("Total de puntos por jugador:", puntos_por_jugador)

# 2. Obtener un conjunto con los mapas jugados
mapas_jugados = set(mapa for _, mapa, _ in partidas)
print("Mapas jugados:", mapas_jugados)

# 3. Calcular el promedio de puntos por jugador
promedio_puntos = {jugador: total / sum(1 for j, _, _ in partidas if j == jugador)
                   for jugador, total in puntos_por_jugador.items()}
print("Promedio de puntos por jugador:", promedio_puntos)

# 4. Determinar en qué mapa se obtuvieron más puntos en total
puntos_por_mapa = {}
for _, mapa, puntos in partidas:
    if mapa in puntos_por_mapa:
        puntos_por_mapa[mapa] += puntos
    else:
        puntos_por_mapa[mapa] = puntos
mapa_max_puntos = max(puntos_por_mapa, key=puntos_por_mapa.get)
print("Mapa con más puntos en total:", mapa_max_puntos)