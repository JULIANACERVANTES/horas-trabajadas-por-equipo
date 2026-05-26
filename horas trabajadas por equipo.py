# Módulo/función encargada de calcular totales y clasificar la jornada
def calcular_horas_semanales(matriz_datos):
    umbral = 40  # Horas estándar establecidas
    resultados = []
    
    # Recorremos cada fila de la matriz (cada recurso/persona)
    for fila in matriz_datos:
        nombre = fila[0]
        # Sumamos las horas de la columna 1 a la 5 (Lunes a Viernes)
        horas_totales = sum(fila[1:6])
        
        # Clasificamos la jornada
        if horas_totales > umbral:
            clasificacion = "Sobretiempo"
        else:
            clasificacion = "Horario Estándar"
        
        # Guardamos los datos del resultado
        resultados.append({
            "nombre": nombre,
            "total_horas": horas_totales,
            "clasificacion": clasificacion
        })
    
    return resultados

# ----------------------
# Datos de entrada
# ----------------------
# Estructura: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
matriz_recursos = [
    ["Juan Pérez", 8, 8, 8, 8, 8],    # Total: 40
    ["María Gómez", 9, 9, 8, 8, 8],    # Total: 42
    ["Carlos Ruiz", 7, 7, 7, 7, 7],    # Total: 35
    ["Ana Martínez", 10, 8, 9, 8, 9]    # Total: 44
]

# ----------------------
# Ejecución del programa
# ----------------------
resultados_finales = calcular_horas_semanales(matriz_recursos)

# ----------------------
# Salida de datos
# ----------------------
print("=" * 60)
print(f"{'NOMBRE DEL RECURSO':<20} | {'TOTAL HORAS':<12} | {'CLASIFICACIÓN':<15}")
print("-" * 60)
for res in resultados_finales:
    print(f"{res['nombre']:<20} | {res['total_horas']:<12} | {res['clasificacion']:<15}")
print("=" * 60)