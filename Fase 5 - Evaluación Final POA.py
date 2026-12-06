# Universidad Nacional Abierta y a Distancia - UNAD
# Estudiante: Daniel Eduardo Campo Tascón
# Programa: Ingeniería de Sistemas
# Grupo: 213022_593
# Tutor: José Gerli Lara Anaya
# Curso: Fundamentos de Programación
# Fase 5 - Evaluación Final POA
# Problema 3 - Reabastecimiento de inventario

def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


inventario = [
    ["A001", "Teclado", 8, 15],
    ["A002", "Mouse", 20, 15],
    ["A003", "Monitor", 4, 10],
    ["A004", "Cable HDMI", 15, 15],
    ["A005", "Memoria USB", 3, 20]
]

print("=" * 60)
print("UNIVERSIDAD NACIONAL ABIERTA Y A DISTANCIA - UNAD")
print("Estudiante: Daniel Eduardo Campo Tascón")
print("Grupo: 213022_593")
print("Programa: Ingeniería de Sistemas")
print("Fase 5 - Evaluación Final POA")
print("=" * 60)
print("SISTEMA DE REABASTECIMIENTO DE INVENTARIO")
print("=" * 60)

total = 0

for articulo in inventario:
    codigo, nombre, actual, minimo = articulo
    cantidad = calcular_pedido(actual, minimo)
    total += cantidad

    print(f"Código: {codigo}")
    print(f"Artículo: {nombre}")
    print(f"Stock actual: {actual}")
    print(f"Stock mínimo: {minimo}")
    print(f"Cantidad a pedir: {cantidad} unidades")

    if cantidad > 0:
        print("Estado: Requiere reabastecimiento")
    else:
        print("Estado: Inventario suficiente")

    print("-" * 60)

print(f"Total de unidades a solicitar: {total}")
print("Proceso finalizado correctamente.")
print("=" * 60)
