# AI_Project – Sistema de recomendación con GitHub Copilot

**Actividad formativa ETVI02 – Unidad 3, Semana 8 (INACAP)**

## Objetivo

Explorar una tendencia emergente de la inteligencia artificial, el desarrollo de software asistido por IA, usando **GitHub Copilot** como herramienta práctica. En este repositorio hay un sistema de recomendación básico en Python, y se documenta cómo Copilot participó en el proceso: generó el mensaje de commit, explicó el código y propuso mejoras.

## Tecnologías utilizadas

- GitHub (repositorio remoto y editor web)
- GitHub Copilot Free (integrado en GitHub y en Microsoft Edge)
- Git (control de versiones)
- Python 3

## Estructura del repositorio

| Archivo | Descripción |
|---|---|
| `recommendation_system.py` | Sistema de recomendación de películas basado en contenido |
| `README.md` | Documentación del proceso |
| `.gitignore` | Plantilla para Python |
| `LICENSE` | Licencia MIT |
| `img/` | Capturas de pantalla del proceso |

---

## Proceso paso a paso

### 1. Cuenta de GitHub y Copilot
Se usó una cuenta de GitHub existente (`damus1`) con **GitHub Copilot Free**, el plan gratuito que viene integrado en GitHub y en el navegador Edge.

### 2. Creación del repositorio
Desde **New repository** se creó `AI_Project` con esta configuración:
- Visibilidad: **pública**
- **README** activado
- **.gitignore** con plantilla **Python**
- Licencia **MIT**

![Configuración del nuevo repositorio](img/01_crear_repositorio.jpg)

Con **Create repository**, GitHub creó el repositorio y el commit inicial:

![Repositorio creado](img/02_repositorio_creado.jpg)

### 3. Creación de `recommendation_system.py` y commit con Copilot
Se agregó el archivo `recommendation_system.py`. Al confirmar los cambios, **GitHub Copilot generó automáticamente la descripción del commit** a partir del código:

> *"Implement a simple content-based recommendation system using cosine similarity to suggest movies based on user preferences."*

![Copilot sugiriendo el mensaje del commit](img/03_commit_copilot.jpg)

![Archivo en el repositorio](img/04_codigo.jpg)

### 4. Análisis del código con Copilot Chat
Con la opción **Ask Copilot about this file** se le pidió: *"Explica en español cómo funciona este sistema de recomendación y sugiere 3 mejoras"*.

![Copilot Chat explicando el código](img/06_copilot_chat.jpg)

Mejoras que propuso Copilot:
1. **Permitir calificaciones** (de 1 a 5 estrellas), para que las películas favoritas pesen más en el perfil.
2. **Ponderar o filtrar géneros poco relevantes**, para que no dominen el perfil.
3. **Añadir metadatos** (actores, directores, año, palabras clave), para que las recomendaciones sean más precisas y variadas.

### 5. Historial de commits

![Historial de commits](img/05_commits.jpg)

### 6. Clonar y ejecutar localmente (Visual Studio Code)

```bash
git clone https://github.com/damus1/AI_Project.git
cd AI_Project
python recommendation_system.py
```

Resultado esperado:

```
Películas que te gustaron: Matrix, Interestelar
Te recomendamos:
  - Inception (similitud: 0.943)
  - Blade Runner (similitud: 0.866)
  - El Padrino (similitud: 0.289)
```

Para subir cambios posteriores:

```bash
git add .
git commit -m "Descripción del cambio"
git push origin main
```

---

## ¿Cómo funciona el sistema de recomendación?

1. Cada película se representa como un vector de géneros (1 si tiene el género y 0 si no).
2. El perfil del usuario es la suma de los vectores de las películas que le gustaron.
3. Se calcula la **similitud coseno** entre el perfil y cada película no vista.
4. Se recomiendan las películas con mayor similitud.

Este enfoque, llamado **filtrado basado en contenido**, es la base de los recomendadores de plataformas como Netflix o Spotify, que lo combinan con filtrado colaborativo y modelos de aprendizaje profundo.

## Reflexión: Copilot como tendencia emergente de IA

GitHub Copilot es un asistente basado en modelos de lenguaje de gran tamaño (LLM) entrenados con grandes volúmenes de código. En esta actividad redactó el mensaje del commit, explicó el programa en lenguaje natural y propuso mejoras coherentes. Aun así, sus resultados **deben revisarse**: puede equivocarse o proponer soluciones poco eficientes o inseguras. La IA no reemplaza a quien programa: es una herramienta que potencia su trabajo cuando se usa con criterio y supervisión humana.

## Referencias

GitHub. (s. f.). *GitHub Copilot documentation*. https://docs.github.com/en/copilot

GitHub. (s. f.). *Getting started with GitHub Copilot*. https://docs.github.com/en/copilot/getting-started-with-github-copilot
