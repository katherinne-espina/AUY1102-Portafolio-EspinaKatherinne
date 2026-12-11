# 01 â€“ EvaluaciÃ³n parcial 2: calidad de software

EvaluÃ© BiblioTech mediante pruebas unitarias, anÃ¡lisis estÃ¡tico, anÃ¡lisis de seguridad, auditorÃ­a de dependencias y pruebas de carga y estrÃ©s. UtilicÃ© Pytest, Flake8, Bandit, pip-audit y GitHub Actions.

| VerificaciÃ³n | Resultado documentado |
|---|---|
| Pytest | 23 aprobadas, 0 fallidas |
| Flake8 | Paso final del pipeline exitoso |
| Bandit | 0 problemas identificados; 213 lÃ­neas analizadas |
| pip-audit | Sin vulnerabilidades conocidas detectadas |
| Carga corregida, 30 usuarios | p95 48 ms; 0 % errores |
| EstrÃ©s, 100 usuarios | p95 164 ms; 0 % errores |
| EstrÃ©s, 300 usuarios | p95 385 ms; 0,033 % errores |
| EstrÃ©s, 500 usuarios | p95 669 ms; 2,6 % errores |
| RecuperaciÃ³n, 10 usuarios | p95 45 ms; 0 % errores |

**AnÃ¡lisis:** el criterio de aceptaciÃ³n para 30 usuarios fue p95 inferior a 500 ms y cero errores. La ejecuciÃ³n corregida cumpliÃ³ ambas condiciones. En estrÃ©s se observÃ³ degradaciÃ³n al aumentar la concurrencia; con 500 usuarios el p95 superÃ³ el umbral y aparecieron errores. La prueba posterior con 10 usuarios mostrÃ³ recuperaciÃ³n bajo carga reducida.

Informe tÃ©cnico: [`proyecto-bibliotech/INFORME.md`](./proyecto-bibliotech/INFORME.md). CÃ³digo y capturas: [`proyecto-bibliotech/`](./proyecto-bibliotech/).

## CÃ³mic
![CÃ³mic de EvaluaciÃ³n 2](./comic/El ISBN que terminaba en cero.png)

Las capturas originales se encuentran en `evidencias/` e incluyen Pytest, Flake8, Bandit, pip-audit, Actions y pruebas de rendimiento.

## MetodologÃ­a y anÃ¡lisis de calidad

La evaluaciÃ³n de BiblioTech combinÃ³ pruebas dinÃ¡micas, anÃ¡lisis estÃ¡tico, auditorÃ­a de dependencias y pruebas de rendimiento.

### Cobertura de las pruebas

Se utilizaron cuatro grupos de pruebas:

- `test_catalogo.py`: validaciÃ³n de ISBN y casos lÃ­mite.
- `test_devolucion.py`: plazos de devoluciÃ³n.
- `test_multas.py`: cÃ¡lculo de multas y lÃ­mites.
- `test_usuarios.py`: registro, bÃºsqueda y autenticaciÃ³n.

La ejecuciÃ³n final de Pytest registrÃ³ 23 pruebas aprobadas y ninguna fallida.

### AnÃ¡lisis de seguridad

Bandit analizÃ³ 213 lÃ­neas de cÃ³digo y no identificÃ³ problemas en su ejecuciÃ³n final. pip-audit tampoco encontrÃ³ vulnerabilidades conocidas en las dependencias examinadas.

La revisiÃ³n manual identificÃ³ dos operaciones que requieren atenciÃ³n: el uso de `eval()` y la construcciÃ³n de comandos mediante `os.system()`. Sus correcciones deben verificarse antes de considerarlas solucionadas.

### EvaluaciÃ³n del rendimiento

La prueba corregida con 30 usuarios registrÃ³ un p95 de 48 ms y cero errores, cumpliendo el criterio de aceptaciÃ³n.

En las pruebas de estrÃ©s se observÃ³ degradaciÃ³n al aumentar la concurrencia: con 300 usuarios apareciÃ³ un 0,033 % de errores y con 500 usuarios los errores alcanzaron el 2,6 %, con un p95 de 669 ms.

### ConclusiÃ³n

La combinaciÃ³n de pruebas unitarias, anÃ¡lisis estÃ¡tico, auditorÃ­a de dependencias y pruebas de carga permitiÃ³ evaluar distintas dimensiones de calidad. Los resultados muestran la importancia de automatizar las verificaciones y complementar las herramientas con revisiÃ³n manual del cÃ³digo.

