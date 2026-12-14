# Piedra, papel o tijera

Proyecto Integrador de Lógica de Programación
*El impacto de las nuevas tecnologías en la sociedad: desarrollo y proyección de soluciones informáticas*

## Integrante
Matias Castro (proyecto individual)
Ingeniería en Software, Universidad Internacional del Ecuador

## Objetivo del sistema
Desarrollar en Python un juego de piedra, papel o tijera contra la computadora, aplicando condicionales, bucles y funciones, y usarlo para analizar cuánto confían las personas en las decisiones de una máquina.

## Descripción de funcionalidades
- Menú principal con tres opciones: mejor de 3, partida libre y salir.
- Jugador contra computadora, que elige al azar.
- Validación de jugadas incorrectas.
- Marcador de victorias, derrotas y empates.

## Cómo ejecutarlo
1. Instalar Python 3.
2. Abrir la carpeta en Visual Studio Code.
3. Ejecutar `python piedra_papel_tijera.py`.

## Diagramas
El repositorio incluye los diagramas de funcionalidad y de arquitectura.

```mermaid
flowchart TD
    J[Jugador] --> M[Menú principal]
    M --> P[Modos: mejor de 3 o partida libre]
    P --> R[Ronda: pide jugada y la computadora elige al azar]
    R --> G[Reglas: decide el ganador]
    G --> S[Marcador en pantalla]
```

## Fecha
 13 de Diciembre de 2026
