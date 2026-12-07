# Fase 5 - Problema 1: Nomina
empleados = [
    ["Carlos", 45, 12000],
    ["Ana", 38, 12000],
    ["Luis", 50, 15000],
    ["Maria", 40, 12000],
    ["Pedro", 42, 15000]
]

def calcular_salario(horas, valor_hora):
    if horas > 40:
        return (40 * valor_hora) + ((horas - 40) * valor_hora * 2)
    else:
        return horas * valor_hora

def mostrar_nomina(matriz):
    total = 0
    for emp in matriz:
        salario = calcular_salario(emp[1], emp[2])
        total += salario
        print(emp[0], salario)
    print("Total a pagar:", total)

mostrar_nomina(empleados)
