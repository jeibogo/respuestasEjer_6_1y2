punto_1 = (11.1198,-74.0321)
punto_2 = (11.1250, -74.0280)
punto_3 = (11.1302, -74.0215)

ruta_avistamiento = [punto_1,punto_2,punto_3]

punto_4 = (11.1355, -74.0150)

ruta_avistamiento.append(punto_4)

ultimo_reporte = ruta_avistamiento[-1]

elevaciones = [850.5, 920.0, 1050.2, 1180.8]

max_elevacion = max(elevaciones)

total_puntos = len(ruta_avistamiento)

print(total_puntos)
print(max_elevacion)
