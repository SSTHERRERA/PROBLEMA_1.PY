sesiones = [
    [101, 12, 30],
    [102, 3, 5],
    [103, 8, 15],
    [104, 15, 40],
    [105, 2, 3]
]

def clasificar_compromiso(horas, mensajes):
    puntaje = horas * 2 + mensajes
    if puntaje >= 50:
        return "Alto"
    elif puntaje >= 20:
        return "Medio"
    else:
        return "Bajo"

def mostrar_informe(matriz):
    print("=== INFORME DE COMPROMISO ===")
    for sesion in matriz:
        clasificacion = clasificar_compromiso(sesion[1], sesion[2])
        print(sesion[0], clasificacion)

mostrar_informe(sesiones)
