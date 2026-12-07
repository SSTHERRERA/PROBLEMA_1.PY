sesiones = [
    [101, 200, 10],
    [102, 30, 2],
    [103, 120, 5],
    [104, 190, 12],
    [105, 45, 1]
]

def clasificar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

def mostrar_informe(matriz):
    print("=== INFORME DE COMPROMISO ===")
    for sesion in matriz:
        clasificacion = clasificar_compromiso(sesion[1], sesion[2])
        print(sesion[0], clasificacion)

mostrar_informe(sesiones)
