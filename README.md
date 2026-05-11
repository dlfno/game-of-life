# Juego de la Vida de Conway

[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)](https://numpy.org/)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge&logo=matplotlib&logoColor=white)](https://matplotlib.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](#licencia)
[![Made with love](https://img.shields.io/badge/Made%20with-%E2%9D%A4-red?style=for-the-badge)](#)

Implementación vectorizada e interactiva del célebre autómata celular de John Conway, escrita íntegramente en Python.

---

## ¿Qué es el Juego de la Vida?

El **Juego de la Vida** es un autómata celular ideado por el matemático británico **John Horton Conway en 1970**. Aunque se llame "juego", no requiere jugadores: su estado evoluciona automáticamente generación tras generación a partir de una configuración inicial, siguiendo unas reglas locales muy simples.

A pesar de su sencillez, el sistema es **Turing-completo** — es decir, puede simular cualquier cómputo posible — y produce una asombrosa variedad de **patrones emergentes**: osciladores, naves espaciales, cañones que disparan planeadores, e incluso estructuras que actúan como puertas lógicas o memorias. Es uno de los ejemplos canónicos de cómo reglas locales triviales pueden dar lugar a comportamiento global complejo.

### Las cuatro reglas

El universo es una cuadrícula bidimensional donde cada celda está **viva** o **muerta**. En cada generación, todas las celdas se actualizan simultáneamente según el número de vecinos vivos (8 vecinos por celda):

1. **Subpoblación** — toda célula viva con menos de 2 vecinos vivos *muere*.
2. **Supervivencia** — toda célula viva con 2 o 3 vecinos vivos *sigue viva*.
3. **Sobrepoblación** — toda célula viva con más de 3 vecinos vivos *muere*.
4. **Reproducción** — toda célula muerta con exactamente 3 vecinos vivos *nace*.

Esta implementación usa **frontera toroidal**: los bordes del grid se conectan, de modo que un planeador que sale por la derecha reaparece por la izquierda.

---

## Características

- ⚡ **Simulación vectorizada con NumPy** — usa `np.roll` para sumar vecinos en C, mucho más rápido que los bucles puros en Python.
- 🎨 **Patrones predefinidos** — `random`, `empty`, `glider`, `blinker`, `pulsar` y el clásico **Gosper Glider Gun**.
- ⌨️ **Controles interactivos** — pausa, reset, paso a paso, limpieza y edición de células con clicks.
- 📊 **Contador en vivo** — número de generación y de células vivas en el título de la ventana.
- 🎛️ **Configurable por CLI** — tamaño, densidad inicial, fps, semilla reproducible y patrón inicial.

---

## Requisitos

- Python **3.9+**
- `numpy >= 1.24`
- `matplotlib >= 3.7`

---

## Instalación

```bash
git clone <url-del-repo>
cd "game of life"
python -m venv .venv
source .venv/bin/activate        # En Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

---

## Ejecución

Uso por defecto (grid 50×50, patrón aleatorio):

```bash
python game_of_life.py
```

Cañón de Gosper en un grid grande, a 10 fps:

```bash
python game_of_life.py --size 80 --pattern gosper --fps 10
```

Lienzo en blanco para dibujar tus propias configuraciones con clicks del ratón:

```bash
python game_of_life.py --pattern empty --size 40
```

Configuración aleatoria reproducible:

```bash
python game_of_life.py --pattern random --density 0.25 --seed 42
```

### Argumentos disponibles

| Flag        | Tipo  | Default  | Descripción                                                          |
|-------------|-------|----------|----------------------------------------------------------------------|
| `--size`    | int   | `50`     | Lado del grid cuadrado.                                              |
| `--pattern` | str   | `random` | `random`, `empty`, `glider`, `blinker`, `pulsar`, `gosper`.          |
| `--density` | float | `0.3`    | Probabilidad de célula viva en el patrón `random` (entre 0.0 y 1.0). |
| `--fps`     | float | `4.0`    | Frames por segundo de la animación.                                  |
| `--seed`    | int   | —        | Semilla del RNG para reproducibilidad.                               |

---

## Controles

| Tecla / Acción | Resultado                                          |
|----------------|----------------------------------------------------|
| `Espacio`      | Pausar / reanudar la simulación.                   |
| `R`            | Reiniciar al patrón inicial.                       |
| `C`            | Limpiar el grid (todas las células mueren).        |
| `S`            | Avanzar una generación (solo cuando está en pausa).|
| `Q`            | Cerrar la ventana.                                 |
| **Click**      | Alternar el estado de la célula bajo el cursor.    |

> 💡 Combina `--pattern empty` + clicks para diseñar tus propias semillas, luego pulsa `Espacio` para verlas evolucionar.

---

## Licencia

Distribuido bajo licencia **MIT**. Siéntete libre de usar, modificar y compartir el código.
