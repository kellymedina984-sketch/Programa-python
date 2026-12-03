# Fase 5 - Evaluacion Final POA
# Fundamentos de Programacion - 213022
# Problema 5: Horas trabajadas por equipo
# Autora: Kelly Medina

# Matriz: [Nombre, Lunes, Martes, Miercoles, Jueves, Viernes]
matriz = [
    ["Ana", 8, 8, 8, 8, 9],
    ["Carlos", 8, 8, 7, 8, 8],
    ["Laura", 9, 9, 9, 9, 9],
    ["Diego", 6, 7, 6, 7, 6],
]

def calcular_total(horas):
    """Suma las horas de la semana de un recurso."""
    return sum(horas)

def clasificar_jornada(total):
    """Clasifica la jornada segun el total semanal."""
    if total > 40:
        return "Sobretiempo"
    else:
        return "Horario estandar"

# Programa principal
print("REPORTE DE HORAS SEMANALES")
print("--------------------------")

for fila in matriz:
    nombre = fila[0]
    horas = fila[1:]
    total = calcular_total(horas)
    clasificacion = clasificar_jornada(total)
    print(f"{nombre}: {total} horas - {clasificacion}")