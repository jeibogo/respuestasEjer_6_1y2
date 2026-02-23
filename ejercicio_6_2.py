pnn_tayrona = {
    "nombre": "PNN Tayrona",
    "area_hectareas" : 15000,
    "abierto_turismo": True ,
    "ecosistemas":  ["Manglar", "Bosque Seco", "Coral"]
}

if not pnn_tayrona.get("fecha_creacion"):
    print("Dato no disponible")

pnn_tayrona["departamento"] = "Magdalena"

observaciones_crudas = ["Manglar", "Coral", "Bosque Seco", "Manglar", "Coral", "Matorral"]

observaciones_unicas = set(observaciones_crudas)

set_ecosistemas = set(pnn_tayrona["ecosistemas"])

result_inter = set_ecosistemas.intersection(observaciones_unicas)
print(result_inter) 
