# 03 – Pipeline con GitHub Actions

## Objetivo
Automatizar las pruebas de una calculadora en Python para que cada `push` y `pull_request` hacia `main` active integración continua.

## Componentes
- `actions/checkout`: descarga el código.
- `actions/setup-python`: configura Python 3.12.
- Pytest: ejecuta las pruebas.
- GitHub Actions: orquesta el workflow y publica el resultado.

## Pruebas y corrección
La calculadora incluye suma, resta, multiplicación y división, además del caso de división por cero que debe generar `ValueError`. Se corrigió una implementación defectuosa de `sumar()` que realizaba una resta en vez de una suma.

El workflow de la práctica está en `evidencias/codigo/pull_request.yml`. También se incluye un workflow ejecutable desde la raíz del portafolio: `.github/workflows/ci.yml`.

## Cómic
![Cómic de GitHub Actions](./comic/comic-pipeline-github-actions.png)

Las capturas documentan el historial de Actions, la validación del pull request, una ejecución fallida y la posterior ejecución corregida.

## Validación local del pipeline

Se ejecutaron las pruebas automatizadas desde la raíz del portafolio mediante:

`python -m pytest -v 03-pipeline-github-actions/test_calculadora.py`

**Resultado:** 5 pruebas aprobadas y 0 fallidas.

Se verificaron las operaciones de suma, resta, multiplicación y división, además del manejo de división por cero. Esta validación permitió comprobar que el archivo de pruebas principal funciona correctamente y evitar conflictos con archivos de evidencia que comparten el mismo nombre.
## Matriz de casos de prueba

| Caso | Entrada | Resultado esperado |
|---|---|---|
| Suma | 2 + 3 | 5 |
| Resta | 10 - 4 | 6 |
| Multiplicación | 3 × 4 | 12 |
| División | 10 / 2 | 5 |
| División por cero | 5 / 0 | ValueError |

Los cinco casos se ejecutaron correctamente mediante Pytest. La prueba de división por cero comprueba el manejo de una excepción para evitar una operación inválida.