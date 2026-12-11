# 01 – Evaluación parcial 2: calidad de software

Evalué BiblioTech mediante pruebas unitarias, análisis estático, análisis de seguridad, auditoría de dependencias y pruebas de carga y estrés. Utilicé Pytest, Flake8, Bandit, pip-audit y GitHub Actions.

| Verificación | Resultado documentado |
|---|---|
| Pytest | 23 aprobadas, 0 fallidas |
| Flake8 | Paso final del pipeline exitoso |
| Bandit | 0 problemas identificados; 213 líneas analizadas |
| pip-audit | Sin vulnerabilidades conocidas detectadas |
| Carga corregida, 30 usuarios | p95 48 ms; 0 % errores |
| Estrés, 100 usuarios | p95 164 ms; 0 % errores |
| Estrés, 300 usuarios | p95 385 ms; 0,033 % errores |
| Estrés, 500 usuarios | p95 669 ms; 2,6 % errores |
| Recuperación, 10 usuarios | p95 45 ms; 0 % errores |

**Análisis:** el criterio de aceptación para 30 usuarios fue p95 inferior a 500 ms y cero errores. La ejecución corregida cumplió ambas condiciones. En estrés se observó degradación al aumentar la concurrencia; con 500 usuarios el p95 superó el umbral y aparecieron errores. La prueba posterior con 10 usuarios mostró recuperación bajo carga reducida.

Informe técnico: [`proyecto-bibliotech/INFORME.md`](./proyecto-bibliotech/INFORME.md). Código y capturas: [`proyecto-bibliotech/`](./proyecto-bibliotech/).

## Cómic
![Cómic de Evaluación 2](./comic/comic-evaluacion-2.png)

Las capturas originales se encuentran en `evidencias/` e incluyen Pytest, Flake8, Bandit, pip-audit, Actions y pruebas de rendimiento.

## Metodología y análisis de calidad

La evaluación de BiblioTech combinó pruebas dinámicas, análisis estático, auditoría de dependencias y pruebas de rendimiento.

### Cobertura de las pruebas

Se utilizaron cuatro grupos de pruebas:

- `test_catalogo.py`: validación de ISBN y casos límite.
- `test_devolucion.py`: plazos de devolución.
- `test_multas.py`: cálculo de multas y límites.
- `test_usuarios.py`: registro, búsqueda y autenticación.

La ejecución final de Pytest registró 23 pruebas aprobadas y ninguna fallida.

### Análisis de seguridad

Bandit analizó 213 líneas de código y no identificó problemas en su ejecución final. pip-audit tampoco encontró vulnerabilidades conocidas en las dependencias examinadas.

La revisión manual identificó dos operaciones que requieren atención: el uso de `eval()` y la construcción de comandos mediante `os.system()`. Sus correcciones deben verificarse antes de considerarlas solucionadas.

### Evaluación del rendimiento

La prueba corregida con 30 usuarios registró un p95 de 48 ms y cero errores, cumpliendo el criterio de aceptación.

En las pruebas de estrés se observó degradación al aumentar la concurrencia: con 300 usuarios apareció un 0,033 % de errores y con 500 usuarios los errores alcanzaron el 2,6 %, con un p95 de 669 ms.

### Conclusión

La combinación de pruebas unitarias, análisis estático, auditoría de dependencias y pruebas de carga permitió evaluar distintas dimensiones de calidad. Los resultados muestran la importancia de automatizar las verificaciones y complementar las herramientas con revisión manual del código.
