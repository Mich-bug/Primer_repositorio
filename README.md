# Primer_repositorio
🐍 Juego Viborita Pro Max

> *"Muy buenas todos guapísimos, aquí mich777 y les presenta su primer videojuego."*

Clásico juego de la serpiente hecho en **Python** utilizando el módulo estándar **`turtle`**, con cuadrícula de fondo, aumento progresivo de velocidad, récord de puntuación y reinicio rápido con `R`.

## ✨ Características

- **Controles con WASD:** Muévete hacia arriba (`W`), abajo (`S`), izquierda (`A`) y derecha (`D`) evitando giros de 180° instantáneos sobre tu propio cuello.
- **Cuadrícula de referencia:** Líneas guía cada `20` píxeles para ubicar mejor los movimientos.
- **Dificultad progresiva:** Cada vez que comes, la comida reaparece en una nueva coordenada alineada a la cuadrícula y el `delay` baja ligeramente (`0.001` s hasta un mínimo de `0.02` s).
- **Puntaje y Récord:** Lleva la cuenta de tus puntos actuales (`+10` por comida) y tu mejor marca durante la sesión.
- **Game Over y reinicio instantáneo:** Al chocar con los bordes o con tu propio cuerpo aparece la pantalla de fin de juego y puedes volver a empezar presionando la tecla **`R`**.

## 🛠️ Requisitos

- **Python 3.x** (no requiere instalar librerías externas; `turtle`, `random` y `time` vienen incluidos en la biblioteca estándar).

## 🚀 Cómo ejecutarlo

1. Clona este repositorio o descarga el archivo del juego (por ejemplo, `viborita.py`).
2. Abre una terminal en la carpeta del proyecto y ejecuta:

```bash
python viborita.py
