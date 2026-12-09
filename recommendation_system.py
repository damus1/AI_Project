"""
recommendation_system.py
Sistema de recomendación simple basado en contenido.
Código inicial generado con apoyo de GitHub Copilot (Actividad formativa ETVI02 - INACAP).

Idea: cada película se describe con géneros. Se arma un vector por película,
se calcula la similitud coseno con los gustos del usuario y se recomiendan
las películas más parecidas que aún no ha visto.
"""

from math import sqrt

# Catálogo de ejemplo: película -> lista de géneros
CATALOGO = {
    "Matrix": ["accion", "ciencia_ficcion"],
    "Interestelar": ["ciencia_ficcion", "drama"],
    "Toy Story": ["animacion", "comedia", "familiar"],
    "El Padrino": ["drama", "crimen"],
    "Mad Max": ["accion", "aventura"],
    "Coco": ["animacion", "familiar", "musical"],
    "Blade Runner": ["ciencia_ficcion", "drama"],
    "Pulp Fiction": ["crimen", "comedia"],
    "Up": ["animacion", "aventura", "familiar"],
    "Inception": ["accion", "ciencia_ficcion", "drama"],
}


def generos_disponibles(catalogo):
    """Devuelve la lista ordenada de todos los géneros del catálogo."""
    return sorted({g for generos in catalogo.values() for g in generos})


def vectorizar(generos, todos_los_generos):
    """Convierte una lista de géneros en un vector binario (1 si tiene el género)."""
    return [1 if g in generos else 0 for g in todos_los_generos]


def similitud_coseno(a, b):
    """Similitud coseno entre dos vectores (0 = nada parecido, 1 = idéntico)."""
    producto = sum(x * y for x, y in zip(a, b))
    norma = sqrt(sum(x * x for x in a)) * sqrt(sum(y * y for y in b))
    return producto / norma if norma else 0.0


def perfil_usuario(vistas, catalogo, todos_los_generos):
    """Suma los vectores de las películas que le gustaron al usuario."""
    perfil = [0] * len(todos_los_generos)
    for titulo in vistas:
        vector = vectorizar(catalogo[titulo], todos_los_generos)
        perfil = [p + v for p, v in zip(perfil, vector)]
    return perfil


def recomendar(vistas, catalogo=CATALOGO, n=3):
    """Devuelve las n películas no vistas más similares al perfil del usuario."""
    todos = generos_disponibles(catalogo)
    perfil = perfil_usuario(vistas, catalogo, todos)
    puntajes = []
    for titulo, generos in catalogo.items():
        if titulo in vistas:
            continue
        puntaje = similitud_coseno(perfil, vectorizar(generos, todos))
        puntajes.append((titulo, round(puntaje, 3)))
    puntajes.sort(key=lambda x: x[1], reverse=True)
    return puntajes[:n]


if __name__ == "__main__":
    vistas = ["Matrix", "Interestelar"]
    print("Películas que te gustaron:", ", ".join(vistas))
    print("Te recomendamos:")
    for titulo, puntaje in recomendar(vistas):
        print(f"  - {titulo} (similitud: {puntaje})")
