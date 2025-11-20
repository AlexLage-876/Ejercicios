import csv
import requests

url = "/home/usuario/Descargas/season-9900.csv"


r = requests.get(url)
open("laliga.csv", "wb").write(r.content)

equipos = {}  
partidos_directos = {}  

with open("laliga.csv", "r", encoding="utf-8") as f:
    lector = csv.DictReader(f)

    for fila in lector:
        local = fila["HomeTeam"]
        visitante = fila["AwayTeam"]
        g_local = int(fila["FTHG"])
        g_visit = int(fila["FTAG"])

        for e in [local, visitante]:
            if e not in equipos:
                equipos[e] = {
                    "puntos": 0,
                    "gf": 0,
                    "gc": 0,
                    "amarillas": 0,
                    "rojas": 0
                }

        equipos[local]["gf"] += g_local
        equipos[local]["gc"] += g_visit
        equipos[visitante]["gf"] += g_visit
        equipos[visitante]["gc"] += g_local

        if g_local > g_visit:
            equipos[local]["puntos"] += 3
        elif g_visit > g_local:
            equipos[visitante]["puntos"] += 3
        else:
            equipos[local]["puntos"] += 1
            equipos[visitante]["puntos"] += 1

        key = tuple(sorted([local, visitante]))
        if key not in partidos_directos:
            partidos_directos[key] = {local: 0, visitante: 0}
        partidos_directos[key][local] += (g_local - g_visit)
        partidos_directos[key][visitante] += (g_visit - g_local)

print("=== GOLES A FAVOR ===")
for equipo, datos in equipos.items():
    print(equipo, "-> GF:", datos["gf"])


def criterios(equipo):
    return (
        
        sum(partidos_directos.get(tuple(sorted([equipo, otro])), {}).get(equipo, 0)
            for otro in equipos if otro != equipo),

        equipos[equipo]["gf"] - equipos[equipo]["gc"],

        equipos[equipo]["gf"],

        -(equipos[equipo]["amarillas"] + equipos[equipo]["rojas"] * 2),

        equipo)

clasificacion = sorted(equipos.keys(), key=lambda e: (equipos[e]["puntos"], *criterios(e)), reverse=True)

print("\n=== CLASIFICACIÓN FINAL ===")
pos = 1
for e in clasificacion:
    print(pos, "-", e, " | Pts:", equipos[e]["puntos"])
    pos += 1
