import csv

# Nombre del archivo CSV (en la misma carpeta)
archivo = "/home/usuario/Descargas/season-9900.csv"

equipos = {}
directos = {}

# ==============================
#         LECTURA DEL CSV
# ==============================
with open(archivo, "r", encoding="utf-8") as f:
    lector = csv.DictReader(f)

    for fila in lector:
        local = fila["HomeTeam"]
        visitante = fila["AwayTeam"]

        gL = int(fila["FTHG"])
        gV = int(fila["FTAG"])

        # Tarjetas (si están vacías => 0)
        yL = int(fila["HY"] or 0)
        yV = int(fila["AY"] or 0)
        rL = int(fila["HR"] or 0)
        rV = int(fila["AR"] or 0)

        # Crear equipos si no existen
        for e in [local, visitante]:
            if e not in equipos:
                equipos[e] = {
                    "puntos": 0,
                    "gf": 0,
                    "gc": 0,
                    "pj": 0,
                    "fair": 0
                }

        # Partidos jugados
        equipos[local]["pj"] += 1
        equipos[visitante]["pj"] += 1

        # Goles a favor y en contra
        equipos[local]["gf"] += gL
        equipos[local]["gc"] += gV
        equipos[visitante]["gf"] += gV
        equipos[visitante]["gc"] += gL

        # Juego limpio
        equipos[local]["fair"] += yL + 2*rL
        equipos[visitante]["fair"] += yV + 2*rV

        # Puntos
        if gL > gV:
            equipos[local]["puntos"] += 3
        elif gV > gL:
            equipos[visitante]["puntos"] += 3
        else:
            equipos[local]["puntos"] += 1
            equipos[visitante]["puntos"] += 1

        # Enfrentamientos directos
        clave = tuple(sorted([local, visitante]))
        if clave not in directos:
            directos[clave] = {local: 0, visitante: 0}
        directos[clave][local] += (gL - gV)
        directos[clave][visitante] += (gV - gL)

# ==============================
#         MOSTRAR GOLES
# ==============================
print("\n====== ESTADÍSTICAS DE EQUIPOS ======")
for eq, d in equipos.items():
    print(f"{eq}: GF={d['gf']}  GC={d['gc']}  PJ={d['pj']}  PTS={d['puntos']}")

# ==============================
#     CR
