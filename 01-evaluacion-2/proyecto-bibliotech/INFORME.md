# INFORME DE CALIDAD: BIBLIOTECH

**Asignatura:** AUY1102 – Ciclo de Vida del Software  
**Proyecto:** BiblioTech – Sistema de préstamos de biblioteca  
**Institución:** Biblioteca Municipal de Los Aromos  
**Estudiante:** Katherinne Espina  
**Usuario GitHub:** katherinne-espina  
**Año académico:** 2026  
**Fecha:** Diciembre de 2026

---

# 1. INTRODUCCIÓN

BiblioTech es un sistema ficticio de gestión de préstamos de libros para la Biblioteca Municipal de Los Aromos.

El objetivo de esta evaluación es analizar la calidad del software mediante la aplicación de diferentes herramientas y técnicas de aseguramiento de calidad durante el ciclo de vida del desarrollo.

Para realizar esta evaluación se utilizaron pruebas unitarias, análisis estático, herramientas de seguridad, auditoría de dependencias, pruebas de carga y estrés e integración continua mediante GitHub Actions.

El trabajo busca identificar defectos, aplicar correcciones, verificar el comportamiento del sistema y evaluar su capacidad de respuesta frente a diferentes niveles de demanda.

# 2. HERRAMIENTAS UTILIZADAS

| Herramienta | Objetivo |
|---|---|
| Pytest | Ejecutar pruebas unitarias y comprobar el comportamiento del sistema. |
| Flake8 | Detectar problemas de estilo y posibles errores estáticos en Python. |
| Bandit | Identificar patrones de código potencialmente inseguros. |
| pip-audit | Detectar vulnerabilidades conocidas en las dependencias. |
| GitHub Actions | Automatizar las verificaciones de calidad mediante integración continua. |
| Prueba de carga | Evaluar el comportamiento del servidor con usuarios simultáneos. |

---

# PARTE 1. LÍNEA BASE

## 1.1. Objetivo

La línea base corresponde a los resultados obtenidos antes de aplicar las correcciones al proyecto.

Su finalidad es establecer el estado inicial del software y permitir una comparación con los resultados obtenidos después de las mejoras.

## 1.2. Resultados iniciales

Los resultados históricos de las herramientas de calidad no se recuperaron completamente. Por este motivo, no se atribuyen valores iniciales que no cuenten con evidencia verificable.

| Herramienta | Comando | Resultado inicial |
|---|---|---|
| Pytest | `python -m pytest -v` | Pendiente de recuperar registro original. |
| Flake8 | `python -m flake8 --count` | Pendiente de recuperar registro original. |
| Bandit | `python -m bandit -r bibliotech` | Pendiente de recuperar registro original. |
| pip-audit | `python -m pip_audit -r requirements.txt --no-deps --disable-pip` | Pendiente de recuperar registro original. |

## 1.3. Importancia de la línea base

La línea base permite comparar el estado inicial del software con el resultado posterior a las correcciones.

Esta comparación facilita evaluar si las modificaciones realizadas mejoraron la calidad, el rendimiento y la seguridad de la aplicación.

---

# PARTE 2. PRUEBAS UNITARIAS

## 2.1. Objetivo

Las pruebas unitarias permiten comprobar el funcionamiento individual de las funciones del sistema, verificando que entreguen los resultados esperados ante diferentes entradas y condiciones.

Para esta evaluación se utilizó Pytest, herramienta que permite automatizar la ejecución de los casos de prueba.

## 2.2. Defectos encontrados

La documentación disponible no permite atribuir con certeza cada una de las 23 pruebas a un defecto original específico y su respectiva corrección.

Por este motivo, se debe completar la siguiente tabla cuando se verifique el historial de cambios del código.

| Función | Prueba que lo evidencia | Causa del defecto | Corrección aplicada |
|---|---|---|---|
| Validación de ISBN | Casos de validación de ISBN | Pendiente de verificar | Pendiente de verificar |
| Devoluciones | Pruebas de plazos de devolución | Pendiente de verificar | Pendiente de verificar |
| Multas | Pruebas de cálculo de multas | Pendiente de verificar | Pendiente de verificar |
| Usuarios | Pruebas de registro y autenticación | Pendiente de verificar | Pendiente de verificar |

## 2.3. Pruebas agregadas

El proyecto contiene pruebas para los siguientes escenarios:

| Archivo | Casos evaluados |
|---|---|
| `test_catalogo.py` | ISBN con guiones, ISBN chileno, ISBN sin guiones, dígito verificador cero, longitud incorrecta, letras y texto vacío. |
| `test_devolucion.py` | Plazos de devolución para estudiantes y docentes. |
| `test_multas.py` | Multas por atraso, topes máximos, ausencia de atraso y días negativos. |
| `test_usuarios.py` | Registro, búsqueda, autenticación y generación de tokens. |

Estas pruebas permiten verificar diferentes condiciones de funcionamiento y valores límite de la aplicación.

## 2.4. Resultado final de Pytest

La ejecución exitosa registrada en GitHub Actions presentó los siguientes resultados:

| Indicador | Resultado |
|---|---:|
| Pruebas recopiladas | 23 |
| Pruebas aprobadas | 23 |
| Pruebas fallidas | 0 |
| Tiempo de ejecución | 0,10 segundos |
| Versión de Python | 3.12.15 |

**Resultado final: 23 passed in 0.10s.**

La ejecución demuestra que todos los casos incluidos en la suite de pruebas fueron aprobados.

Esto permite verificar que las funcionalidades cubiertas por las pruebas mantienen el comportamiento esperado.

---

# PARTE 3. ANÁLISIS ESTÁTICO (FLAKE8)

## 3.1. Objetivo

Flake8 es una herramienta de análisis estático que permite revisar el código fuente sin ejecutar la aplicación.

Su objetivo es identificar problemas de estilo, convenciones de programación y determinadas condiciones que pueden afectar la mantenibilidad del software.

## 3.2. Resultados finales

La ejecución de Flake8 en GitHub Actions finalizó correctamente.

| Indicador | Resultado |
|---|---|
| Herramienta | Flake8 |
| Comando registrado en el pipeline | `python -m flake8 bibliotech` |
| Estado de GitHub Actions | Exitoso |
| Cantidad exacta de observaciones | Pendiente de recuperar |

## 3.3. Observaciones detectadas

No se dispone del registro completo de las observaciones de Flake8 para identificar códigos, archivos y líneas específicas.

| Código | Archivo y línea | Significado | Corrección |
|---|---|---|---|
| Pendiente | Pendiente | Recuperar salida completa de Flake8. | Pendiente de verificar. |

**Resultado final:** el paso Flake8 finalizó exitosamente en GitHub Actions.

Es importante señalar que una ejecución exitosa del pipeline no permite afirmar por sí sola que existan cero observaciones sin disponer de la salida completa de la herramienta.

---

# PARTE 4. ANÁLISIS DE SEGURIDAD

## 4.1. Bandit

Bandit es una herramienta de análisis estático de seguridad para proyectos desarrollados en Python.

Su función es identificar patrones de programación que podrían representar riesgos de seguridad.

### Resultado de la ejecución final

| Indicador | Resultado |
|---|---:|
| Líneas de código analizadas | 213 |
| Problemas identificados | 0 |
| Severidad alta | 0 |
| Severidad media | 0 |
| Severidad baja | 0 |

Resultado registrado:

`No issues identified.`

La ejecución final no identificó problemas de seguridad mediante los patrones analizados por Bandit.

Sin embargo, la ausencia de alertas no garantiza que la aplicación esté completamente libre de vulnerabilidades.

### Hallazgos automatizados

No se identificaron hallazgos automatizados en la ejecución final.

| ID | Severidad | Archivo | Resultado |
|---|---|---|---|
| Sin hallazgos | No aplica | No aplica | 0 problemas identificados |

## 4.2. pip-audit

pip-audit es una herramienta que permite revisar las dependencias del proyecto y detectar vulnerabilidades conocidas asociadas a los paquetes utilizados.

### Resultado de la ejecución final

El registro de GitHub Actions mostró:

`No known vulnerabilities found.`

| Indicador | Resultado |
|---|---|
| Herramienta | pip-audit |
| Estado | Exitoso |
| Vulnerabilidades conocidas encontradas | Ninguna |

Este resultado indica que la auditoría no encontró vulnerabilidades conocidas en las dependencias examinadas.

No se dispone del inventario histórico de versiones para identificar qué paquetes fueron actualizados ni sus versiones originales.

## 4.3. Revisión manual de seguridad

Durante la revisión del código de `bibliotech/reportes.py` se identificaron dos operaciones que requieren atención.

### Hallazgo 1: Uso de eval()

Código identificado:

`return eval(formula, {}, datos)`

**Riesgo:**

La función `eval()` permite evaluar expresiones de Python. Si recibe información no confiable, podría ejecutar instrucciones no autorizadas.

Esto representa un riesgo de ejecución de código arbitrario.

**Medida correctiva propuesta:**

Reemplazar `eval()` por un analizador de expresiones controlado que permita únicamente operaciones matemáticas y variables previamente autorizadas.

### Hallazgo 2: Uso de os.system()

Código identificado:

`os.system("cp biblioteca.db respaldos/" + nombre_archivo)`

**Riesgo:**

La construcción de comandos del sistema mediante concatenación de información externa puede permitir una inyección de comandos.

Un usuario podría intentar manipular el nombre del archivo para introducir instrucciones no autorizadas.

**Medida correctiva propuesta:**

Reemplazar la ejecución de comandos del sistema por funciones seguras de manipulación de archivos, como `shutil.copy()`, y validar el nombre y destino del archivo.

### Estado de los hallazgos

Los dos riesgos fueron identificados mediante revisión manual.

La implementación y verificación de las correcciones deben confirmarse en el código antes de considerar ambos problemas solucionados.

Estos hallazgos demuestran que las herramientas automatizadas deben complementarse con revisiones técnicas manuales.

---

# PARTE 5. PRUEBAS DE CARGA Y ESTRÉS

## 5.1. Objetivo

Evaluar el comportamiento del servidor de búsqueda de BiblioTech cuando diferentes cantidades de usuarios realizan búsquedas simultáneamente.

Para esta evaluación se utilizó el archivo:

`carga/prueba_carga.py`

La herramienta simula usuarios mediante hilos de ejecución y registra los siguientes indicadores:

- Peticiones por segundo.
- Tiempo mediano de respuesta (p50).
- Percentil 95 de respuesta (p95).
- Cantidad y porcentaje de errores.

## 5.2. Criterio de aceptación

La biblioteca establece el siguiente requisito para el inicio de semestre:

Con 30 usuarios simultáneos, el 95 % de las búsquedas debe responder en menos de 500 milisegundos y no deben existir errores.

Por lo tanto, para cumplir el criterio deben satisfacerse simultáneamente las dos condiciones:

1. Tiempo p95 inferior a 500 ms.
2. Cero errores durante la ejecución.

## 5.3. Línea base: antes de corregir

Las primeras pruebas realizadas sobre la implementación original del servidor presentaron tiempos de respuesta cercanos a los 2.000 ms.

### Resultados iniciales

| Usuarios | Peticiones/s | p95 (ms) | Errores (%) | ¿Cumple? |
|---:|---:|---:|---:|:---:|
| 10 | 5 | 2.090 | 0 | No |
| 30 | 14 | 2.086 | 0 | No |
| 60 | 27 | 2.089 | 0 | No |

Los resultados muestran que el servidor presentaba tiempos de respuesta superiores al límite de aceptación establecido.

Aunque no se registraron errores, la lentitud impedía cumplir el requisito de rendimiento.

## 5.4. Diagnóstico y corrección

Durante el análisis del archivo `carga/servidor.py` se identificó un problema relacionado con la utilización del mecanismo de sincronización mediante `candado`.

En la implementación original, la consulta al catálogo se ejecutaba dentro del bloque protegido por el candado.

Esto provocaba que las solicitudes tuvieran que esperar para ejecutar sus consultas, limitando el procesamiento simultáneo.

### Corrección aplicada

Se modificó el método `do_GET()` para ejecutar la consulta al catálogo fuera del bloque protegido.

El contador de visitas se mantuvo protegido mediante el candado para evitar actualizaciones simultáneas incorrectas.

De esta manera, el servidor permite que las consultas se ejecuten concurrentemente, respetando la capacidad definida mediante el semáforo.

También se modificó la dirección utilizada por el generador de carga, reemplazando `localhost` por `127.0.0.1`, lo que permitió reducir los tiempos de respuesta en el entorno Windows utilizado.

Se mantuvieron los parámetros establecidos en el examen:

- `CAPACIDAD = 15`
- `TIEMPO_CONSULTA = 0.02`
- `ESPERA_MAXIMA = 1.0`

No se modificaron los parámetros de capacidad ni el tiempo de consulta.

### Resultado después de la corrección

| Usuarios | Peticiones/s | p95 (ms) | Errores (%) | ¿Cumple? |
|---:|---:|---:|---:|:---:|
| 30 | 184 | 48 | 0 | Sí |

La prueba registró 300 peticiones exitosas, con un tiempo p95 de 48 ms y cero errores.

El resultado demuestra una mejora significativa respecto de la línea base.

El servidor cumple el criterio de aceptación establecido para 30 usuarios simultáneos.

## 5.5. Pruebas de estrés

La prueba de estrés permite evaluar el comportamiento del sistema al incrementar considerablemente la cantidad de usuarios simultáneos.

Su objetivo es identificar los límites de capacidad y observar cómo responde la aplicación cuando la demanda supera las condiciones habituales.

### Resultados de las pruebas de estrés

| Usuarios | Peticiones/s | p95 (ms) | Errores (%) | ¿Cumple? |
|---:|---:|---:|---:|:---:|
| 100 | 469 | 164 | 0 | Sí |
| 300 | 642 | 385 | 0,033 | No |
| 500 | 687 | 669 | 2,6 | No |
| 10 (recuperación) | 85 | 45 | 0 | Sí |

### Análisis de los resultados

**Prueba con 100 usuarios**

El sistema procesó 1.000 peticiones, alcanzando 469 peticiones por segundo, con un p95 de 164 ms y cero errores.

El resultado fue satisfactorio.

**Prueba con 300 usuarios**

El sistema procesó 3.000 peticiones, alcanzando 642 peticiones por segundo y un p95 de 385 ms.

Se registró una petición fallida de un total de 3.000, equivalente aproximadamente al 0,033 %.

Aunque el p95 se mantuvo bajo los 500 ms, la existencia de un error provocó que no se cumpliera el criterio estricto de cero errores.

**Prueba con 500 usuarios**

El sistema procesó 5.000 peticiones, alcanzando 687 peticiones por segundo.

El p50 fue de 531 ms y el p95 alcanzó 669 ms.

Además, se registraron 129 errores, equivalentes al 2,6 % de las solicitudes.

Este resultado evidencia una degradación importante del rendimiento y problemas de disponibilidad ante una carga elevada.

### Punto de quiebre

A partir de las mediciones realizadas, se observa que el primer error aparece durante la prueba con 300 usuarios.

Con 500 usuarios, el sistema presenta una degradación considerable, superando el límite de respuesta establecido y generando errores.

Por lo tanto, el punto de degradación se encuentra entre 100 y 300 usuarios en las cargas ensayadas, aunque no se determinó un umbral exacto.

No se puede afirmar que todos los errores correspondan específicamente a respuestas HTTP 503, ya que las mediciones disponibles registran errores de petición, pero no identifican individualmente todos sus códigos de respuesta.

### Recuperación del servidor

Después de finalizar la prueba con 500 usuarios, se realizó una nueva ejecución con 10 usuarios simultáneos.

Los resultados fueron:

| Indicador | Resultado |
|---|---:|
| Usuarios | 10 |
| Peticiones totales | 100 |
| Peticiones por segundo | 85 |
| Tiempo p50 | 24 ms |
| Tiempo p95 | 45 ms |
| Errores | 0 |

El servidor volvió a responder correctamente, con un p95 de 45 ms y cero errores.

Esto demuestra que recuperó su capacidad de respuesta bajo una carga reducida después de la prueba de estrés.

### Recomendación para la biblioteca

Se recomienda mantener como referencia operativa el cumplimiento del criterio de 30 usuarios simultáneos para el inicio del semestre.

También se recomienda:

- Ejecutar pruebas de rendimiento periódicamente.
- Monitorear los tiempos de respuesta y los errores.
- Evaluar la capacidad del servidor antes de incrementar la cantidad de usuarios.
- Implementar mecanismos de monitoreo y alertas.
- Realizar nuevas pruebas de estrés para determinar con mayor precisión los límites de capacidad.

---

# PARTE 6. PIPELINE DE CALIDAD

## 6.1. Integración continua

Se implementó un pipeline de calidad utilizando GitHub Actions.

Su objetivo es automatizar las verificaciones del proyecto cada vez que se realizan cambios en el repositorio.

El archivo de configuración se encuentra en:

`.github/workflows/calidad.yml`

### Etapas del pipeline

El pipeline realiza las siguientes actividades:

1. Descarga el código del repositorio.
2. Configura el entorno de Python.
3. Instala las herramientas y dependencias necesarias.
4. Ejecuta las pruebas unitarias mediante Pytest.
5. Realiza el análisis estático mediante Flake8.
6. Ejecuta el análisis de seguridad mediante Bandit.
7. Audita las dependencias mediante pip-audit.

## 6.2. Evidencia de ejecución

**Repositorio GitHub:**

https://github.com/katherinne-espina/auy1102-ep2-Espina-Borquez

**Ejecuciones de GitHub Actions:**

https://github.com/katherinne-espina/auy1102-ep2-Espina-Borquez/actions

Se recuperó una ejecución exitosa del workflow.

### Resultados comprobados

| Herramienta | Resultado |
|---|---|
| Pytest | 23 pruebas aprobadas. |
| Flake8 | Paso exitoso. |
| Bandit | 0 problemas identificados. |
| pip-audit | Sin vulnerabilidades conocidas. |

La ejecución exitosa demuestra que los pasos configurados en el pipeline finalizaron correctamente.

La integración continua permite repetir automáticamente las verificaciones y detectar posibles problemas antes de incorporar cambios al proyecto.

---

# PARTE 7. ANÁLISIS

## 7.1. Análisis estático y dinámico

El análisis estático examina el código fuente sin ejecutar el programa.

Su objetivo es identificar problemas de calidad, patrones inseguros y posibles vulnerabilidades antes de que el software llegue a producción.

El análisis dinámico evalúa el comportamiento del sistema durante su ejecución, permitiendo comprobar los resultados de las funciones y observar el comportamiento frente a diferentes condiciones.

### Clasificación de herramientas

| Herramienta | Tipo de análisis | Función |
|---|---|---|
| Pytest | Dinámico | Comprueba el comportamiento de las funciones mediante pruebas automatizadas. |
| Flake8 | Estático | Revisa la calidad, estructura y estilo del código. |
| Bandit | Estático | Identifica patrones de código potencialmente inseguros. |
| pip-audit | Auditoría de dependencias | Revisa vulnerabilidades conocidas en los paquetes instalados. |
| Prueba de carga | Dinámico | Evalúa el comportamiento del servidor con usuarios simultáneos. |

Cada herramienta tiene un alcance diferente y complementario.

Por ejemplo, Pytest permite detectar errores funcionales, mientras que Flake8 identifica problemas de calidad del código.

Bandit permite encontrar patrones de programación potencialmente inseguros y pip-audit identifica vulnerabilidades conocidas en las dependencias.

Las pruebas de carga permiten descubrir problemas de rendimiento y concurrencia que no necesariamente aparecen durante las pruebas unitarias.

## 7.2. Pruebas de regresión

Una prueba de regresión permite comprobar que las modificaciones realizadas para solucionar un defecto no provoquen nuevos errores en funcionalidades que anteriormente funcionaban correctamente.

En BiblioTech, la suite de 23 pruebas unitarias constituye una base para realizar verificaciones de regresión.

Estas pruebas permiten comprobar nuevamente:

- Validación de ISBN.
- Fechas de devolución.
- Cálculo de multas.
- Registro y autenticación de usuarios.
- Generación de tokens.

Al ejecutar nuevamente las pruebas después de realizar modificaciones, se verifica que las funcionalidades cubiertas sigan entregando los resultados esperados.

Sin estas verificaciones, una corrección podría solucionar un problema y afectar accidentalmente otra funcionalidad del sistema.

Por lo tanto, las pruebas de regresión ayudan a mantener la estabilidad del software durante su evolución.

## 7.3. Pruebas de integración, carga y estrés

### a) Propuesta de prueba de integración

Se propone implementar una prueba de integración que permita verificar el funcionamiento conjunto de los módulos de catálogo, usuarios y préstamos.

**Herramienta:** Pytest.

**Escenario propuesto:**

1. Registrar un usuario en el sistema.
2. Buscar un libro disponible en el catálogo.
3. Validar el ISBN del libro.
4. Registrar el préstamo asociado al usuario.
5. Calcular la fecha de devolución.
6. Verificar que la información del préstamo se conserve correctamente.

**Criterio de aceptación:**

El flujo completo debe ejecutarse correctamente, sin errores, y los datos registrados deben coincidir con los resultados esperados en todos los pasos.

Esta prueba permite comprobar la comunicación y funcionamiento conjunto de diferentes módulos.

### b) Diferencia entre prueba de carga y prueba de estrés

La prueba de carga evalúa el comportamiento del sistema ante una cantidad esperada de usuarios simultáneos.

En esta evaluación se utilizó el requisito de 30 usuarios para comprobar si BiblioTech podía responder adecuadamente durante el inicio del semestre.

La prueba de estrés, en cambio, incrementa la demanda para identificar los límites de capacidad y observar cómo se comporta el sistema cuando supera sus condiciones habituales.

En BiblioTech se realizaron pruebas con 100, 300 y 500 usuarios simultáneos.

Los resultados demostraron que el sistema mantuvo un comportamiento satisfactorio con 100 usuarios, comenzó a registrar errores con 300 y presentó una degradación importante con 500 usuarios.

**¿Por qué el defecto del servidor no podía detectarse con pruebas unitarias?**

Porque las pruebas unitarias normalmente verifican funciones de manera individual y no reproducen necesariamente múltiples solicitudes simultáneas.

El problema identificado en el servidor estaba relacionado con la concurrencia y la utilización del mecanismo de sincronización mediante candados.

Por lo tanto, fue necesario realizar pruebas de carga para observar el comportamiento real de las solicitudes concurrentes.

**Recomendación para el inicio de semestre:**

Se recomienda mantener como objetivo mínimo el cumplimiento de 30 usuarios simultáneos, considerando que la prueba corregida registró un p95 de 48 ms y cero errores.

También se recomienda monitorear el sistema y realizar pruebas periódicas para prevenir problemas de rendimiento cuando aumente la demanda.

## 7.4. Evaluación de herramientas

| Herramienta | Qué detecta | Etapa del ciclo de vida / pipeline | Qué NO detecta | Costo de no usarla |
|---|---|---|---|---|
| Pytest | Errores funcionales y resultados inesperados. | Desarrollo y pruebas. | Vulnerabilidades desconocidas y problemas de concurrencia no simulados. | Defectos funcionales en producción. |
| Flake8 | Problemas de estilo y determinadas condiciones del código. | Desarrollo e integración continua. | Errores funcionales y vulnerabilidades complejas. | Mayor dificultad de mantenimiento. |
| Bandit | Patrones de código potencialmente inseguros. | Desarrollo e integración continua. | Todos los problemas de seguridad y errores lógicos. | Riesgos de seguridad no identificados. |
| pip-audit | Vulnerabilidades conocidas en dependencias. | Gestión de dependencias e integración continua. | Vulnerabilidades propias del código y problemas de configuración. | Uso de paquetes vulnerables. |
| Prueba de carga | Lentitud, errores y límites de capacidad. | Pruebas de rendimiento. | Errores funcionales aislados y vulnerabilidades estáticas. | Problemas de disponibilidad ante alta demanda. |

## 7.5. Recomendación

Si el equipo de BiblioTech solo pudiera mantener dos puertas de calidad en su pipeline, se recomienda priorizar Pytest y Bandit.

### Primera puerta: Pytest

Pytest permite detectar tempranamente defectos funcionales y verificar que las principales operaciones del sistema funcionen correctamente.

Su utilización permite comprobar las funcionalidades después de cada modificación y disminuir el riesgo de introducir nuevos errores.

### Segunda puerta: Bandit

Bandit permite identificar patrones de código potencialmente inseguros antes de incorporar los cambios al proyecto.

Su utilización contribuye a detectar riesgos de seguridad durante las etapas de desarrollo e integración continua.

### Justificación

La selección de ambas herramientas responde a la importancia de verificar tanto la calidad funcional como la seguridad del software.

Pytest permite comprobar que la aplicación funcione correctamente, mientras que Bandit ayuda a identificar posibles riesgos de seguridad.

La ejecución frecuente de estas verificaciones favorece la detección temprana de defectos y reduce los costos de corrección en etapas posteriores.

Aunque estas dos herramientas sean prioritarias, se recomienda mantener Flake8, pip-audit y las pruebas de rendimiento como verificaciones complementarias dentro del proceso de calidad.

---

# 8. CONCLUSIÓN

La evaluación de calidad de BiblioTech permitió aplicar diferentes herramientas y técnicas de aseguramiento de calidad durante el ciclo de vida del software.

Mediante Pytest se verificó el funcionamiento de 23 pruebas unitarias, obteniendo un resultado de 23 pruebas aprobadas y ninguna fallida.

El análisis estático realizado mediante Flake8 finalizó correctamente en GitHub Actions. Por su parte, Bandit no identificó problemas de seguridad en el análisis final y pip-audit no reportó vulnerabilidades conocidas en las dependencias examinadas.

La revisión manual permitió identificar riesgos potenciales relacionados con el uso de `eval()` y `os.system()`, demostrando que las herramientas automatizadas deben complementarse con análisis técnico del código.

Uno de los principales resultados de la evaluación fue la optimización del servidor de búsqueda de BiblioTech.

Inicialmente, las pruebas presentaron tiempos de respuesta cercanos a los 2.000 ms. Después de identificar y corregir el problema relacionado con el uso del candado durante las consultas al catálogo, y ajustar la dirección utilizada por el generador de carga, se obtuvo un tiempo p95 de 48 ms con 30 usuarios simultáneos y cero errores.

Las pruebas de estrés permitieron observar que el sistema mantuvo un comportamiento satisfactorio con 100 usuarios, comenzó a registrar errores con 300 y presentó una degradación considerable con 500 usuarios.

Finalmente, la prueba de recuperación con 10 usuarios registró un p95 de 45 ms y cero errores, demostrando que el servidor recuperó su capacidad de respuesta bajo una carga reducida.

En conclusión, la aplicación de pruebas automatizadas, análisis estático, auditorías de dependencias, revisión manual y pruebas de rendimiento contribuye a mejorar la confiabilidad, seguridad y mantenibilidad del software.

La evaluación también demuestra la importancia de implementar procesos de integración continua que permitan detectar problemas oportunamente y mantener un proceso de mejora continua.

---

**FIN DEL INFORME DE CALIDAD BIBLIOTECH**

**Asignatura:** AUY1102 – Ciclo de Vida del Software  
**Estudiante:** Katherinne Espina  
**Año:** 2026